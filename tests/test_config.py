from src.config import get_config


def test_config_contains_model_and_limits():
    config = get_config()

    assert config is not None
    assert config["model_name"]
    assert config["max_input_length"] > 0
    assert config["max_new_tokens"] > 0
