"""Configuration for the inference service."""

MODEL_NAME = "sshleifer/tiny-gpt2"
MAX_INPUT_LENGTH = 2000
MAX_NEW_TOKENS = 64


def get_config():
    """Return service configuration values."""
    return {
        "model_name": MODEL_NAME,
        "max_input_length": MAX_INPUT_LENGTH,
        "max_new_tokens": MAX_NEW_TOKENS,
    }
