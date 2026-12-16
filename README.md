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
   Loading reads weights from disk (or downloads them), allocates memory and builds the model. For real LLMs this takes seconds to minutes and uses gigabytes of memory. Doing it on every request would add that cost to each response, waste CPU or GPU time, and could run out of memory when requests run in parallel. This service loads the model once in the FastAPI lifespan hook, and a lock ensures it is loaded only once.

2. Why is a health endpoint useful?
   It lets load balancers, container orchestrators (Docker, Kubernetes) and monitoring tools check, without running inference, whether the process is alive and ready. They can then restart an unhealthy container or stop sending it traffic. Here, `/health` also reports `model_loaded`, so readiness (model in memory) can be told apart from plain liveness.

3. What should happen when inference fails?
   The service should log the full error for operators. It should return a clear error to the client, such as HTTP 500 with a generic message, without leaking internal details or stack traces. The failure should still count in metrics, and the process should stay up for the next request. Invalid input is the client's fault and is reported separately as 422, so the two kinds of failure can be told apart. A production service might also retry, apply timeouts, or fall back to another model.

4. Why should application logic be separated from the API layer?
   `service.py` holds the validation and inference rules and knows nothing about HTTP. `api.py` only maps HTTP requests to those rules and their errors to status codes. This lets each layer be tested on its own with simple fakes, lets the same logic be reused from a CLI, batch job or other framework, and keeps changes in one layer from breaking the other.

5. What metrics would you monitor in a real production LLM service?
   - Traffic: request rate and number of concurrent requests.
   - Latency: p50, p95 and p99, as well as averages. For LLMs, also time to first token and tokens per second.
   - Errors, split into client errors (4xx), server errors (5xx) and timeouts.
   - Input and output token counts, and the cost per request.
   - Queue depth, GPU or CPU utilization, and memory use.
   - Model load time and readiness.
   - Quality signals: user feedback, safety-filter hits, refusal rate, and drift in the input distribution.

6. What limitations does this simple service have?
   - `sshleifer/tiny-gpt2` produces meaningless text.
   - Metrics are in-memory, per process and reset on restart. They give only a count and an average, with no percentiles, no error counts and no Prometheus format.
   - Inference runs one request at a time, with no batching, streaming, timeouts or limits on concurrent requests.
   - There is no authentication, rate limiting, or input and output safety filtering.
   - The input limit counts characters, not tokens.
   - The model is downloaded at startup instead of being baked into the image.
   - There is a single replica with no GPU support and no model versioning or rollout strategy.

## Copilot Policy

GitHub Copilot may help with FastAPI, Pydantic, mocking, error handling, Docker, debugging, and Ruff. You remain responsible for understanding, reviewing, and testing the generated code.
