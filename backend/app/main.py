# FastAPI backend for StarBornToolBox 后端 API
from fastapi import FastAPI

from backend.app.catalog import catalog_data

app = FastAPI(title="StarBornToolBox")

@app.get("/")
async def root():
    return {"message": "StarBornToolBox backend is running"}

# 健康检查：前端概览页用它判断后端是否在线
@app.get("/api/health")
def health():
    return {"OK": True}

# 图鉴数据：每次请求都从 data/catalog/catalog.json 现读，改了数据文件不用重启后端
@app.get("/api/catalog")
def catalog():
    return catalog_data()