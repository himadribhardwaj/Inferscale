from fastapi import FastAPI

app = FastAPI(
    title="InferScale",
    description="Distributed AI Model Serving and Optimisation Platform",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "project": "InferScale",
        "message": "Welcome to InferScale",
        "status": "running",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }