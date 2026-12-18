
from fastapi import FastAPI

app = FastAPI(
    title="AdmissionX AI",
    description="University Admission Monitoring System"
)


@app.get("/")
async def home():
    return {
        "name": "AdmissionX AI",
        "status": "running",
        "message": "Welcome!"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}

