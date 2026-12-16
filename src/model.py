"""Hugging Face model loading and inference helpers."""

import threading

from .config import MAX_NEW_TOKENS, MODEL_NAME

_model = None
_tokenizer = None
_load_lock = threading.Lock()


def _load_hugging_face_components():
    """Download (or read from cache) the model and tokenizer."""
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_NAME, clean_up_tokenization_spaces=True
    )
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    model.eval()
    return model, tokenizer


def load_model():
    """Load the tokenizer and model once for application lifetime."""
    global _model, _tokenizer
    if _model is None:
        with _load_lock:
            if _model is None:
                model, tokenizer = _load_hugging_face_components()
                _tokenizer = tokenizer
                _model = model
    return _model


def is_model_loaded() -> bool:
    """Report whether the model is ready to serve requests."""
    return _model is not None


def predict(text: str) -> str:
    """Generate a response for input text."""
    model = load_model()
    tokenizer = _tokenizer

    inputs = tokenizer(text, return_tensors="pt")
    outputs = model.generate(
        **inputs,
        max_new_tokens=MAX_NEW_TOKENS,
        do_sample=False,
        pad_token_id=getattr(tokenizer, "eos_token_id", None),
    )

    # Return only the generated continuation, not the echoed prompt.
    prompt_length = len(inputs["input_ids"][0])
    generated = tokenizer.decode(outputs[0][prompt_length:], skip_special_tokens=True)
    return generated.strip()
