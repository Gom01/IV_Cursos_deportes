FROM python:3-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

RUN useradd cursodeportes && mkdir /app && chown cursodeportes /app

ENV UV_PROJECT_ENVIRONMENT=/app/.venv \
    UV_NO_SYNC=1 \
    UV_NO_CACHE=1

USER cursodeportes

RUN --mount=type=bind,source=pyproject.toml,target=/app/pyproject.toml \
    --mount=type=bind,source=uv.lock,target=/app/uv.lock \
    uv sync --locked --no-install-project --project /app/

WORKDIR /app/test
ENTRYPOINT ["uv", "run", "rr", "test"]
