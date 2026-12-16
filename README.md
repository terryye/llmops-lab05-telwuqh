# LLMOps Assignment 3: Deploying and Operating an LLM Service

This assignment builds on PromptOps and ModelOps by turning a lightweight Hugging Face model into a small, testable inference service.

## Objective

You will practice the operational lifecycle:

```text
Model -> Inference Application -> API -> Testing -> Container -> Health/Metrics
```

The goal is an understandable local service, not a production-scale platform. The instructor-selected model is configured as `sshleifer/tiny-gpt2` in `src/config.py`.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
```

## Test-Driven Workflow

The starter repository contains real tests and incomplete functions marked `# TODO: STUDENT IMPLEMENT`. Run the tests first; they should fail meaningfully before the TODOs are completed.

```bash
make test
```

For each failure, find the related TODO, ask GitHub Copilot for help, implement and review the change, and run the tests again. Model tests use fakes so ordinary unit tests do not download or execute the Hugging Face model.

## Commands

```bash
make install
make test
make lint
make check
make run
make build
```

Run `make check` and `make build` before submitting. The Docker image can be started with:

```bash
docker run -p 8000:8000 llmops-assignment-3
```

## Local API Checks

With `make run` running in another terminal:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text":"The database connection is failing."}'
curl http://localhost:8000/metrics
```

## Assignment Tasks

Complete the TODOs in configuration, model loading and inference, service validation, FastAPI endpoints, request handling, and metrics. Load the model once at application lifetime rather than once per request. Keep model logic in `src/model.py`, application behavior in `src/service.py`, and HTTP concerns in `src/api.py`.

## Operational Analysis

Add your answers below after implementing the service:

1. Why should the model be loaded once rather than for every request?
2. Why is a health endpoint useful?
3. What should happen when inference fails?
4. Why should application logic be separated from the API layer?
5. What metrics would you monitor in a real production LLM service?
6. What limitations does this simple service have?

## Copilot Policy

GitHub Copilot may help with FastAPI, Pydantic, mocking, error handling, Docker, debugging, and Ruff. You remain responsible for understanding, reviewing, and testing the generated code.
