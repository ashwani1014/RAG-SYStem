
from fastapi import APIRouter

from app.api.v1.endpoints import router as general_router
from app.api.v1.health import router as health_router
from app.api.v1.queries import router as query_router

api_router = APIRouter()

api_router.include_router(general_router)
api_router.include_router(
    health_router,
    prefix="/health"
)
api_router.include_router(query_router)
