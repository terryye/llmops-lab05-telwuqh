PYTHON ?= python3

.PHONY: install lint test check run build

install:
	$(PYTHON) -m pip install -r requirements.txt

lint:
	$(PYTHON) -m ruff check .

test:
	$(PYTHON) -m pytest -v

check: lint test

run:
	uvicorn src.api:app --host 0.0.0.0 --port 8000

build:
	docker build -t llmops-assignment-3 .
