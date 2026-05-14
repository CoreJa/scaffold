from fastapi import FastAPI

from scaffold_app.api.router import root_router
from scaffold_app.core.config import settings
from scaffold_app.core.lifespan import lifespan
from scaffold_app.core.logger import setup_logger
from scaffold_app.core.middleware import register_middlewares


def create_app() -> FastAPI:
    setup_logger()
    _app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.APP_VERSION,
        openapi_url="/openapi.json" if settings.DOCS_ENABLED else None,
        lifespan=lifespan,
    )
    register_middlewares(_app)
    _app.include_router(root_router)
    return _app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("scaffold_app.main:app", host=settings.APP_HOST, port=settings.APP_PORT, access_log=False)
