"""Application service layer for inference requests."""

from .config import MAX_INPUT_LENGTH, MODEL_NAME
from .model import predict


def generate_response(text: str) -> dict:
    """Validate input, run inference, and return a stable response."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    if len(text) > MAX_INPUT_LENGTH:
        raise ValueError(f"text must be at most {MAX_INPUT_LENGTH} characters")

    return {"response": predict(text), "model": MODEL_NAME}
