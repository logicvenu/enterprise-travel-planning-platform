from fastapi import FastAPI

app = FastAPI(
    title="Enterprise Travel Planning Platform",
    version="0.2.0",
)

@app.get("/")
async def root():
    return {
        "application": "Enterprise Travel Planning Platform",
        "version": "0.2.0",
        "status": "Running",
    }

@app.get("/health")
async def health():
    return {
        "status": "Healthy",
    }