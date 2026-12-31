FROM python:3-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

RUN useradd cursodeportes

ENV UV_PROJECT_ENVIRONMENT=/app/.venv \
    PYTHONPATH=/app/test/src \
    UV_NO_CACHE=1

COPY --chown=cursodeportes pyproject.toml uv.lock /app/
USER cursodeportes

RUN uv sync --locked --no-install-project --project /app/

WORKDIR /app/test
ENTRYPOINT ["uv", "run", "--no-sync", "rr", "test"]