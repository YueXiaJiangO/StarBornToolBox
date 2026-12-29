# FastAPI backend for StarBornToolBox 后端 API
from fastapi import FastAPI

app = FastAPI(title="StarBornToolBox")

@app.get("/")
async def root():
    return {"message": "StarBornToolBox backend is running"}

@app.get("/api/health")
def health():
    return {"OK": True}

@app.get("/api/catalog")
def catalog():
    return {
        "items":[
            {"id": 1, "name": "Test Project1"},
            {"id": 2, "name": "Test Project2"},
            {"id": 3, "name": "Test project3"},
        ]
    }