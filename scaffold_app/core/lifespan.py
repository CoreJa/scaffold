import logging
from contextlib import asynccontextmanager

import anyio
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from scaffold_app.core.config import settings
from scaffold_app.core.spa import SPAStaticFiles
from scaffold_app.models.app import AppState

_logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app_state = AppState()

    if settings.ASSETS_PATH.exists():
        app.mount(settings.ASSETS_URL, StaticFiles(directory=settings.ASSETS_PATH), name="assets")
    app.mount("/", SPAStaticFiles(directory=settings.FRONTEND_PATH, html=True), name="spa")

    # possible background task
    stop_event = anyio.Event()
    async with anyio.create_task_group() as tg:
        tg.start_soon(_background_task, 60, stop_event)
        yield {"app_state": app_state}
        stop_event.set()


async def _background_task(sleep_interval: int, stop_event: anyio.Event):
    """for demonstration only, prod-level code should be somewhere else"""
    while not stop_event.is_set():
        _logger.info("Scheduled background task printing...")
        with anyio.move_on_after(sleep_interval):
            await stop_event.wait()
