from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Response schema for the health check endpoint."""

    status: str
    service: str


class InfoResponse(BaseModel):
    """Response schema for the service info endpoint."""

    name: str
    version: str
    environment: str


class ReadyResponse(BaseModel):
    """Response schema for the readiness check endpoint."""

    ready: bool
    service: str
