from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Response schema for the health check endpoint."""

    status: str = Field(..., description="Current service health status")
    service: str = Field(..., description="Service identifier")


class InfoResponse(BaseModel):
    """Response schema for the service info endpoint."""

    name: str
    version: str
    environment: str


class ReadyResponse(BaseModel):
    """Response schema for the readiness check endpoint."""

    ready: bool
    service: str
