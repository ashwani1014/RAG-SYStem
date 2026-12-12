
from pydantic import BaseModel, Field, ConfigDict


class CitationSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )

    document_id: str = Field(
        min_length=1,
        max_length=100
    )

    chunk_id: str = Field(
        min_length=1,
        max_length=100
    )

    filename: str = Field(
        min_length=1,
        max_length=255
    )

    page_number: int | None = Field(
        default=None,
        ge=1
    )
