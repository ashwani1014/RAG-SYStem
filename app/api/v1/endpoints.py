
from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """Return service health status."""
    return {
        "status": "healthy",
        "service": "rag-system",
    }


@router.get("/info")
async def service_info():
    """Return basic service metadata."""
    return {
        "name": "RAG-SYStem",
        "version": "0.1.0",
    }


@router.get("/ready")
async def readiness_check():
    """Return service readiness status."""
    return {
        "ready": True,
        "service": "rag-system",
    }
