FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
# CPU-only torch wheels: the default PyPI wheels bundle several GB of CUDA libraries.
RUN pip install --no-cache-dir \
    --extra-index-url https://download.pytorch.org/whl/cpu \
    -r requirements.txt

COPY src ./src

EXPOSE 8000

CMD ["uvicorn", "src.api:app", "--host", "0.0.0.0", "--port", "8000"]
