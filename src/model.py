"""Hugging Face model loading and inference helpers."""

from .config import MAX_NEW_TOKENS, MODEL_NAME  # noqa: F401

_model = None
_tokenizer = None


def load_model():
    """Load the tokenizer and model once for application lifetime."""
    # TODO: STUDENT IMPLEMENT
    pass


def predict(text: str) -> str:
    """Generate a response for input text."""
    # TODO: STUDENT IMPLEMENT
    pass
