"""FastAPI application for the LLM inference service."""

from fastapi import FastAPI
from pydantic import BaseModel

from .metrics import get_metrics  # noqa: F401
from .service import generate_response  # noqa: F401

app = FastAPI(title="LLMOps Assignment 3")


class PredictionRequest(BaseModel):
    """Request body for model inference."""

    text: str


@app.get("/health")
def health():
    # TODO: STUDENT IMPLEMENT
    pass


@app.post("/predict")
def predict(request: PredictionRequest):
    # TODO: STUDENT IMPLEMENT
    pass


@app.get("/metrics")
def metrics():
    # TODO: STUDENT IMPLEMENT
    pass
