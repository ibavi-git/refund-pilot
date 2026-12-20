
from fastapi import FastAPI

app = FastAPI(
    title="RefundPilot API",
    description="Agentic AI-powered refund resolution system",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to RefundPilot",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
