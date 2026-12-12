
from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class DocumentSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )

    document_id: str = Field(
        min_length=1,
        max_length=100
    )

    filename: str = Field(
        min_length=1,
        max_length=255
    )

    content_type: Literal[
        "application/pdf",
        "text/plain",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ]

    tenant_id: str = Field(
        min_length=1,
        max_length=100
    )

    status: Literal[
        "pending",
        "processing",
        "processed",
        "failed"
    ] = "pending"

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
