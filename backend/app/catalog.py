from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parents[2]
CATALOG_PATH = BASE_DIR / "data" / "catalog.json"

def catalog_data():
    with CATALOG_PATH.open("r", encoding="utf-8") as f:
            return json.load(f)