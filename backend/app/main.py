from fastapi import FastAPI

app = FastAPI(title="StarBornToolBox")

@app.get("/api/health")
def health():
    return {"OK": True}