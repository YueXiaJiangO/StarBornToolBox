# FastAPI backend for StarBornToolBox 后端 API
from fastapi import FastAPI

from backend.app.catalog import catalog_data

app = FastAPI(title="StarBornToolBox")

@app.get("/")
async def root():
    return {"message": "StarBornToolBox backend is running"}

@app.get("/api/health")
def health():
    return {"OK": True}

@app.get("/api/catalog")
def catalog():
    return catalog_data()