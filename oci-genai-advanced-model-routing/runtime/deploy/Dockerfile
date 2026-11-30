FROM python:3.12.13-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY runtime/requirements.lock /app/requirements.lock
RUN pip install --no-cache-dir -r /app/requirements.lock
COPY runtime/retail /app/retail
COPY runtime/artifacts /app/artifacts
COPY files/scenario /app/data
RUN useradd --uid 10001 --create-home retail
USER 10001
ENV RETAIL_DATA_DIR=/app/data PYTHONUNBUFFERED=1
CMD ["python", "-m", "retail.app"]
