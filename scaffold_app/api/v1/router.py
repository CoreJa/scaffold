from fastapi import APIRouter

from scaffold_app.api.v1.endpoints.item import router as items_router

router = APIRouter(prefix="/v1")
router.include_router(items_router)
