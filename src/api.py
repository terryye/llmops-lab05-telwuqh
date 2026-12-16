"""FastAPI application for the LLM inference service."""

import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .config import MAX_INPUT_LENGTH, MODEL_NAME
from .metrics import get_metrics, record_latency, record_request
from .model import is_model_loaded, load_model
from .service import generate_response

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load the model once when the application starts."""
    load_model()
    yield


app = FastAPI(title="LLMOps Assignment 3", lifespan=lifespan)


class PredictionRequest(BaseModel):
    """Request body for model inference."""

    text: str = Field(min_length=1, max_length=MAX_INPUT_LENGTH)


class PredictionResponse(BaseModel):
    """Response body for model inference."""

    response: str
    model: str


@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL_NAME, "model_loaded": is_model_loaded()}


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    record_request()
    start = time.perf_counter()
    try:
        return generate_response(request.text)
    except (TypeError, ValueError) as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    except Exception as error:
        logger.exception("inference failed")
        raise HTTPException(status_code=500, detail="inference failed") from error
    finally:
        record_latency(time.perf_counter() - start)


@app.get("/metrics")
def metrics():
    return get_metrics()
