# FastAPI backend for StarBornToolBox 后端 API
from pathlib import Path
import io, re, sys, json

from fastapi import FastAPI

BASE_DIR = Path(__file__).resolve().parents[2]
CATALOG_PATH = BASE_DIR / "data" / "catalog.json"

app = FastAPI(title="StarBornToolBox")

@app.get("/")
async def root():
    return {"message": "StarBornToolBox backend is running"}

@app.get("/api/health")
def health():
    return {"OK": True}

@app.get("/api/catalog")
def catalog():
    with CATALOG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)