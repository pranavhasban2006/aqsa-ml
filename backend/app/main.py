from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AQSA-ML API", description="Adaptive Query-Aware Semantic Data Anonymization System with ML Utility Feedback", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.api.endpoints import dataset

app.include_router(dataset.router, prefix="/api/v1/dataset", tags=["dataset"])

@app.get("/")
def read_root():
    return {"message": "Welcome to AQSA-ML API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
