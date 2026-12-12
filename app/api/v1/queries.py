
from fastapi import APIRouter

from app.schemas.queries import QuerySchema

router = APIRouter(
    prefix="/queries",
    tags=["Queries"]
)


@router.post("/")
async def submit_query(payload: QuerySchema):

    return {
        "message": "Query received successfully",
        "question": payload.question,
        "top_k": payload.top_k
    }
