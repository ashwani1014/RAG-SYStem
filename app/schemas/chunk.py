
from pydantic import BaseModel, Field, ConfigDict


class ChunkSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )

    chunk_id: str = Field(
        min_length=1,
        max_length=100
    )

    document_id: str = Field(
        min_length=1,
        max_length=100
    )

    tenant_id: str = Field(
        min_length=1,
        max_length=100
    )

    content: str = Field(
        min_length=1,
        max_length=10000
    )

    chunk_index: int = Field(
        ge=0
    )

    page_number: int | None = Field(
        default=None,
        ge=1
    )
