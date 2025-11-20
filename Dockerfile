# Use Python 3.11 slim image as base
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    git \
    && rm -rf /var/lib/apt/lists/*

RUN pip install hatch

COPY pyproject.toml README.md LICENSE.txt ./
COPY src/ ./src/
COPY tests/ ./tests/

RUN hatch env create server

ENTRYPOINT ["hatch", "run", "server:app"]
