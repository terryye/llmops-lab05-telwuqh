from src import model


def test_load_model_initializes_cached_components(monkeypatch):
    class FakeTokenizer:
        pass

    class FakeModel:
        pass

    monkeypatch.setattr(
        model,
        "_load_hugging_face_components",
        lambda: (FakeModel(), FakeTokenizer()),
        raising=False,
    )

    result = model.load_model()

    assert result is not None
    assert model._model is result
    assert model._tokenizer is not None


def test_predict_returns_text(monkeypatch):
    class FakeTokenizer:
        def __call__(self, text, return_tensors):
            return {"input_ids": [[1]]}

        def decode(self, tokens, skip_special_tokens):
            return "generated answer"

    class FakeModel:
        def generate(self, **inputs):
            return [[1, 2]]

    monkeypatch.setattr(model, "_model", FakeModel())
    monkeypatch.setattr(model, "_tokenizer", FakeTokenizer())

    assert model.predict("hello") == "generated answer"
