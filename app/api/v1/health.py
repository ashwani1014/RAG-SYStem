
from fastapi import APIRouter, HTTPException, status

router = APIRouter(tags=["Health"])


@router.get("/live")
async def liveness_check():
    return {
        "status": "alive"
    }


@router.get("/ready")
async def readiness_check():
    # For now, only application availability is checked.
    # Database and vector store checks will be added later.
    dependencies_ready = True

    if not dependencies_ready:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Application is not ready"
        )

    return {
        "status": "ready",
        "checks": {
            "application": "available"
        }
    }
