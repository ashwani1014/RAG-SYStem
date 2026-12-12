
from pydantic import BaseModel, Field, ConfigDict


class QuerySchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )

    question: str = Field(
        min_length=3,
        max_length=2000
    )

    tenant_id: str = Field(
        min_length=1,
        max_length=100
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=20
    )
