"""
抓取 promilia.wiki 的全部奇波图鉴数据，写入 data/catalog/catalog.json。

流程：
1. 从 /pet?size=all 列表页收集所有 /pet/<数字> 详情页路径（约 216 只）
2. 逐个请求详情页，解析名称、图鉴编号和 dl 属性表
3. 用 CatalogItem 做结构校验（字段名与前端/后端约定一致）
4. 全部成功后按图鉴编号排序，原子写入 data/catalog/catalog.json

运行：uv run python scripts/sync_promilia.py
数据约定和字段映射说明见 docs/STEP3_DATA_SYNC.md
"""
import json, os, re, time
from pathlib import Path
import httpx
from selectolax.lexbor import LexborHTMLParser
from pydantic import BaseModel

# 站点根地址；httpx.Client(base_url=...) 会和 "/pet/..." 这样的相对路径拼成完整 URL
BASE_URL = "https://promilia.wiki"
# 项目根目录：脚本在 scripts/ 下，parents[1] 就是 F:\StarBornToolBox
ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "data" / "catalog" / "catalog.json"

# 页面中文标签 -> 数据模型英文键的对照表（值保持中文，不翻译）
FIELD_KEYS = {
    "战斗定位": "role",
    "阶段": "stage",
    "家园工种": "homestead_job",
    "种族": "race",
    "体型": "size",
    "骑乘类型": "riding",
    "异色": "diff_color",
    "对决标签": "battle_tag",
}

# 一条奇波记录的数据模型；字段名必须与 frontend/src/App.vue 里的 CatalogItem 一致，
# 写入 catalog.json 时由 save_catalog() 用 model_dump() 转回普通字典
class CatalogItem(BaseModel):
    id: int          # 站内 pet ID（/pet/<id> 里的数字），以后可直接作数据库主键
    dex_num: str     # 图鉴编号，可能带字母后缀，如 "11A" / "83B"
    name: str
    role: str
    stage: str
    homestead_job: str
    race: str
    size: str
    riding: str
    diff_color: str
    battle_tag: str

def pet_paths(client: httpx.Client) -> list[str]:
    """抓列表页，返回所有详情页的相对路径，如 ['/pet/500258', ...]。

    只保留 /pet/<数字> 形式的链接（排除 /pet/factors 等子页面）；
    列表页有重复链接，用 dict.fromkeys 去重并保持顺序。
    """
    r = client.get("/pet?size=all", timeout=15)
    r.raise_for_status()
    r.encoding = r.encoding or 'utf-8'
    parser = LexborHTMLParser(r.text)
    hrefs = []
    for a in parser.css("a[href]"):
        href = a.attrs.get("href") or ""
        if re.fullmatch(r"/pet/\d+",href):
            hrefs.append(href)
    return list(dict.fromkeys(hrefs))

def parse_pet(html: str, source_id: int) -> CatalogItem:
    """把一张详情页的 HTML 解析成 CatalogItem（纯解析，不发网络请求）。

    source_id 是站点 URL /pet/<数字> 里的数字，存为 item.id。
    """
    parser = LexborHTMLParser(html)
    dex = parser.css_first('span[class*="pet-detail-hero_number"]') # 图鉴编号
    name = parser.css_first('h1') # 奇波名称
    dl = parser.css_first('dl[class*="pet-detail-hero_attributes"]') # 详情
    if dex is None or name is None or dl is None:
        raise RuntimeError("没找到元素或属性, 可能页面结构变了")
    #print(dl)

    # dl 里每个 div 是一行 <dt>中文名</dt><dd>值</dd>，先收成 {中文名: 值}
    fields = {}
    for row in dl.css('div'):
        dt = row.css_first('dt')
        dd = row.css_first('dd')
        if dt is None or dd is None:
            continue
        fields[dt.text(strip=True)] = dd.text(strip=True)

    # 检查页面字段是否齐全，缺了立刻报错，别静默写出空值
    missing = [cn for cn in FIELD_KEYS if cn not in fields]
    if missing:
        raise RuntimeError(f"页面缺少字段：{missing}")

    # 图鉴编号形如 "No.1"、"No.11A"、"No.83B"；去掉 "No." 后存 dex_num
    dex_text = dex.text(strip=True).removeprefix("No.")
    if not re.fullmatch(r"\d+[A-Z]?", dex_text):
        raise RuntimeError(f"图鉴编号格式不认识：{dex_text!r}")
    item = {
        "id": source_id,      # 站内 ID，不等于图鉴编号
        "dex_num": dex_text,  # 展示用图鉴编号，可能带字母后缀
        "name": name.text(strip=True),
        **{eng: fields[cn] for cn, eng in FIELD_KEYS.items()},  # role/stage/... 英文键，中文值
    }
    return CatalogItem.model_validate(item)

def fetch_pet(client: httpx.Client, path: str) -> CatalogItem:
    """请求单只奇波详情页并解析；HTTP 非 2xx 会抛异常，由 main 捕获。"""
    r = client.get(path)
    r.raise_for_status()
    # "/pet/500748" -> source_id = 500748
    source_id = int(path.rsplit("/", 1)[-1])
    return parse_pet(r.text, source_id)

def sort_key(it: CatalogItem) -> tuple[int, str]:
    """按图鉴编号自然排序：先比数字部分，再比字母后缀（1, 2, ..., 11, 11A, 12）。"""
    m = re.fullmatch(r"(\d+)([A-Z]?)", it.dex_num)
    if not m:
        raise ValueError(f"非法图鉴编号: {it.dex_num}")
    return int(m.group(1)), m.group(2)

def save_catalog(items: list[CatalogItem]) -> None:
    """把全部条目按图鉴编号排序后写入 catalog.json。

    id 是站内 pet ID（乱序），所以排序用 dex_num；
    先写 .json.tmp 再 os.replace，保证中途出错也不会留下半个 JSON。
    """
    items = sorted(items, key=sort_key)
    # model_dump() 把 Pydantic 模型转成 dict；ensure_ascii=False 保留中文
    data = {"items": [it.model_dump() for it in items]}
    tmp = CATALOG_PATH.with_suffix(".json.tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, CATALOG_PATH)


def main() -> None:
    """整体流程：列表页 -> 逐个详情页抓取 -> 全部成功才写入，否则打印失败清单。"""
    # 整个任务共用一个 Client（连接池复用），timeout 防止请求卡死
    with httpx.Client(base_url=BASE_URL, timeout=20, follow_redirects=True) as client:
        paths = pet_paths(client)
        if not paths:
            raise RuntimeError("列表页没有找到奇宠链接，页面结构可能变了")
        print(f"发现 {len(paths)} 只奇波")
        items, failed = [], []  # failed 保存 (路径, 错误信息)，用于最后汇总
        for i, path in enumerate(paths, 1):
            # 单页失败只记录不中断；每页之间 sleep 0.3 秒对站点友好
            try:
                items.append(fetch_pet(client, path))
            except Exception as exc:
                failed.append((path, str(exc)))
            if i % 20 == 0 or i == len(paths):
                print(f"进度 {i}/{len(paths)},失败 {len(failed)}")
            time.sleep(0.3)
        if failed:
            print("有失败页面，暂不覆盖 catalog.json: ")
            for path, err in failed:
                print(path ,err)
        else:
            save_catalog(items)
            print(f"已写入 {len(items)} 条到 catalog.json")
    pass

if __name__ == "__main__":
    main()