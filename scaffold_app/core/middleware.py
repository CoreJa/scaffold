import logging
import time
from http import HTTPStatus
from uuid import uuid4

from fastapi import FastAPI, Request
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

from scaffold_app.core.config import settings

logger = logging.getLogger(__name__)


def register_middlewares(app: FastAPI) -> None:
    app.add_middleware(ProxyHeadersMiddleware, trusted_hosts=settings.TRUSTED_PROXY_IPS)

    @app.middleware("http")
    async def access_log_middleware(request: Request, call_next):
        start = time.perf_counter()
        request_id = request.headers.get("x-request-id") or uuid4().hex
        response = await call_next(request)
        response.headers["x-request-id"] = request_id

        if request.url.path == "/health":
            return response

        client_ip = request.client.host if request.client else "unknown"  # type: ignore[return-value]
        duration_ms = (time.perf_counter() - start) * 1000
        status_str = HTTPStatus(response.status_code).phrase if response.status_code in HTTPStatus else ""
        logger.info(
            f"{client_ip} - {request_id} - {request.method} {request.url} - "
            f"{response.status_code} {status_str} - {duration_ms:.2f}ms",
            extra={
                "request_id": request_id,
                "client_ip": client_ip,
                "method": request.method,
                "path": request.url.path,
                "query": request.url.query,
                "status_code": response.status_code,
                "duration_ms": duration_ms,
            },
        )
        return response
