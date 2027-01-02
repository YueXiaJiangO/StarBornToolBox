from pathlib import Path
import json

# 本文件路径是 backend/app/catalog.py，parents[2] 即项目根目录
BASE_DIR = Path(__file__).resolve().parents[2]
CATALOG_PATH = BASE_DIR / "data" / "catalog" / "catalog.json"

def catalog_data():
    # 显式 utf-8：Windows 默认编码是 GBK，不写会把中文读乱
    with CATALOG_PATH.open("r", encoding="utf-8") as f:
            return json.load(f)