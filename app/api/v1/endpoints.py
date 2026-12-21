from fastapi import APIRouter

from app.core.config import get_settings
from app.schemas.system import HealthResponse, InfoResponse, ReadyResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Return service health status."""
    return HealthResponse(status="healthy", service="rag-system")


@router.get("/info", response_model=InfoResponse)
async def service_info() -> InfoResponse:
    """Return basic service metadata."""
    settings = get_settings()
    return InfoResponse(name=settings.APP_NAME, version=settings.APP_VERSION)


@router.get("/ready", response_model=ReadyResponse)
async def readiness_check() -> ReadyResponse:
    """Return service readiness status."""
    return ReadyResponse(ready=True, service="rag-system")
