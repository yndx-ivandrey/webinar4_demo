FROM python:3.14.6-slim

ENV TZ=Europe/Moscow \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_SYSTEM_PYTHON=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_NO_DEV=1 \
    PYTHONPATH=/code

RUN apt-get update \
    && apt-get install -y --no-install-recommends netcat-openbsd tzdata \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.11.21 /uv /uvx /bin/

RUN useradd -m appuser \
  && mkdir -p /code/static && chown -R appuser:appuser /code

WORKDIR /code

COPY --chown=appuser:appuser pyproject.toml uv.lock ./
USER appuser

RUN uv sync --frozen --no-dev --no-install-project                                                                                       

COPY --chown=appuser:appuser . .

ENTRYPOINT ["/code/docker/api/entrypoint.sh"]
