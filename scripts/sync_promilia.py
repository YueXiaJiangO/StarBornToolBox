#手动或定时运行，抓取数据
import httpx
from selectolax.lexbor import LexborHTMLParser
from pydantic import BaseModel

# 字典中英对照表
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

response = httpx.get('https://promilia.wiki/pet/500258')
response.encoding = response.encoding or 'utf-8'

if response.status_code == 200:
    parser = LexborHTMLParser(response.text)
    dex = parser.css_first('span[class*="pet-detail-hero_number"]')
    name = parser.css_first('h1')
    dl = parser.css_first('dl[class*="pet-detail-hero_attributes"]')
    if dex is None or name is None or dl is None:
        raise RuntimeError("没找到元素或属性, 可能页面结构变了")
    #print(dl)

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

    dex_text = dex.text(strip=True).removeprefix("No.")
    item = {
        "id": int(dex_text),
        "dex_num": dex_text,
        "name": name.text(strip=True),
        **{eng: fields[cn] for cn, eng in FIELD_KEYS.items()},  # role/stage/... 英文键，中文值
    }
    print(item)
    #with open("temp.html", mode='w', encoding='utf-8') as f:
        #f.write(response.text)
#print(response.text)
#<div class="pet-detail-hero_metadata__cMbWv">
# <span class="pet-detail-hero_number__GNdA7">No.1</span>
# <span class="pet-detail-hero_tag__zqcNv">异生类·兽形族 · 辅助</span>
#</div>

#<dl class="pet-detail-hero_attributes__rMHY4">
# <div><dt>战斗定位</dt><dd>辅助</dd></div>
# <div><dt>阶段</dt><dd>幼年期</dd></div>
# <div><dt>家园工种</dt><dd>耕作</dd></div>
# <div><dt>种族</dt><dd>异生类·兽形族</dd></div>
# <div><dt>体型</dt><dd>小</dd></div>
# <div><dt>骑乘类型</dt><dd>不可骑乘</dd></div>
# <div><dt>异色</dt><dd>无</dd></div>
# <div><dt>对决标签</dt><dd>远程、成长</dd></div>
#</dl>