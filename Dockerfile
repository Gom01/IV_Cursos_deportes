FROM python:3-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

RUN useradd unprivileged

ENV UV_PROJECT_ENVIRONMENT=/app/.venv
ENV PYTHONPATH=/app/test/src
ENV UV_NO_CACHE=1

COPY --chown=unprivileged pyproject.toml uv.lock /app/
USER unprivileged

RUN uv sync --locked --no-install-project --project /app/

WORKDIR /app/test
ENTRYPOINT ["uv", "run", "--no-sync", "rr", "test"]