# Generic Handler Scaffold

A reusable FastAPI scaffold with a clean layered structure and a deliberately simple `item` example:

- `api/`: HTTP routing and protocol layer
- `dependencies/`: dependency wiring and reusable request-time composition
- `services/`: business rules and workflow orchestration
- `repositories/`: storage access and persistence adapters
- `models/`: request, response, and application state models
- `core/`: config, logging, middleware, lifespan, and static asset mounting
- `webui/`: a static control panel hosted directly by the backend

The current demo does not use a real database. Item data lives in `AppState.items` and is accessed through `InMemoryItemRepository`, which keeps the structure realistic while staying lightweight.

## What the scaffold currently demonstrates

The sample resource is a generic `item`, and the request flow is intentionally explicit:

```text
endpoint -> dependency -> service -> repository -> AppState.items
```

### Built-in endpoints

- `GET /health`
- `GET /api/v1/items`
- `POST /api/v1/items`
- `GET /api/v1/items/{item_id}`
- `PATCH /api/v1/items/{item_id}`
- `DELETE /api/v1/items/{item_id}`

### Built-in static UI

The root path `/` serves `webui/index.html`, a small API workbench that lets you:

- inspect the current architecture at a glance
- create, update, and delete demo items
- observe request / response payloads in a live log panel
- jump directly to `/docs` and `/health`

## Project layout

```text
handler/
├── Dockerfile
├── README.md
├── pyproject.toml
├── uv.lock
├── .env.example
├── scaffold_app/
│   ├── main.py
│   ├── api/
│   │   ├── router.py
│   │   ├── root_endpoints.py
│   │   └── v1/
│   │       ├── router.py
│   │       └── endpoints/
│   │           └── item.py
│   ├── core/
│   │   ├── config.py
│   │   ├── context.py
│   │   ├── lifespan.py
│   │   ├── logger.py
│   │   ├── middleware.py
│   │   └── spa.py
│   ├── dependencies/
│   │   ├── app.py
│   │   └── item.py
│   ├── models/
│   │   ├── app.py
│   │   └── item.py
│   ├── repositories/
│   │   └── item.py
│   └── services/
│       └── item.py
└── webui/
    ├── index.html
    └── assets/
        └── app.css
```

## Why the service / repository split is kept

This scaffold is intentionally small, but the boundaries are already set up for growth:

- `endpoint` stays thin and only handles HTTP concerns
- `service` owns business logic such as generating `item_id` and updating timestamps
- `repository` hides storage details; today it is `InMemoryItemRepository`
- when you later switch to a database, you can replace the repository implementation without rewriting the endpoints

## Why `AppState.items` exists

`AppState.items` is a demo-only in-memory store.

It is useful for a scaffold because it is:

- simple to understand
- fast to run
- free of database setup
- still structured enough to demonstrate dependency injection and repository evolution

It is **not** persistent and will be cleared on restart.

## Quick start

```bash
cd handler
uv sync --frozen --dev
uv run python -m scaffold_app.main
```

Then open:

- `http://127.0.0.1:8000/` — static API workbench
- `http://127.0.0.1:8000/docs` — OpenAPI docs
- `http://127.0.0.1:8000/health` — health endpoint
- `http://127.0.0.1:8000/api/v1/items` — example resource endpoint

## Configuration

Settings are centralized in `scaffold_app/core/config.py`. The current surface includes:

- `PROJECT_NAME`
- `DOCS_ENABLED`
- `APP_HOST`
- `APP_PORT`
- `APP_VERSION`
- `LOG_LEVEL`
- `LOG_FORMAT`
- `TRUSTED_PROXY_IPS`
- `FRONTEND_PATH`
- `ASSETS_URL`

`TRUSTED_PROXY_IPS` is a `list[str]`, so its environment variable input should be a JSON array string, for example:

```bash
TRUSTED_PROXY_IPS='["127.0.0.1","10.0.0.0/8","172.16.0.0/12","192.168.0.0/16"]'
```

See `.env.example` for a minimal starting point.

## Current status

- `tests/` is currently empty by design
- `webui/` is plain static HTML/CSS/JS with no frontend build step
- `item` is intentionally generic so you can swap it for your own domain resource later

## When you are ready to add a database

The natural evolution path is:

1. keep `ItemService`
2. replace `InMemoryItemRepository` with a DB-backed repository
3. adjust dependency wiring in `dependencies/item.py`
4. keep ORM / SQL concerns out of the endpoint layer

That means the structure is already prepared for this future shape:

```text
endpoint -> service -> repository -> ORM / DB
```

## Good fit for

- internal tools
- admin APIs
- demos and proofs of concept
- small to medium services that need a clean start
- projects that want to begin with in-memory storage and later move to a real database
