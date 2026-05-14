FROM astral/uv:0.10.12-python3.14-trixie AS backend-build

WORKDIR /handler

COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev --no-install-project --compile --link-mode=copy

FROM python:3.14-slim-trixie

WORKDIR /handler

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/handler/.venv/bin:${PATH}" \
    APP_HOST="0.0.0.0" \
    APP_PORT=8000

RUN groupadd --gid 10001 app \
    && useradd --uid 10001 --gid 10001 --create-home --shell /usr/sbin/nologin app \
    && chown -R app:app /handler

USER app
EXPOSE 8000

COPY --from=backend-build --chown=app:app /handler/.venv ./.venv

COPY --chown=app:app README.md ./README.md
COPY --chown=app:app webui ./webui
COPY --chown=app:app scaffold_app ./scaffold_app

ARG APP_VERSION="unknown"
ENV APP_VERSION=${APP_VERSION}

CMD ["python", "-m", "scaffold_app.main"]



