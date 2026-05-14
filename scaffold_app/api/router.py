from fastapi import APIRouter

from scaffold_app.api.root_endpoints import router as common_router
from scaffold_app.api.v1.router import router as v1_router

api_router = APIRouter(prefix="/api")
api_router.include_router(v1_router)

root_router = APIRouter(tags=["default"])
root_router.include_router(api_router)
root_router.include_router(common_router)
