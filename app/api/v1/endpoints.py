from fastapi import APIRouter

from app.core.config import get_settings
from app.schemas.rag import IngestRequest, IngestResponse, QueryRequest, QueryResponse
from app.schemas.system import HealthResponse, InfoResponse, ReadyResponse
from app.services.rag_service import RAGService

router = APIRouter()
rag_service = RAGService()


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


@router.post("/query", response_model=QueryResponse)
async def query_rag(payload: QueryRequest) -> QueryResponse:
    """Handle a RAG query request."""
    return await rag_service.answer_query(query=payload.query, top_k=payload.top_k)


@router.post("/ingest", response_model=IngestResponse)
async def ingest_document(payload: IngestRequest) -> IngestResponse:
    """Ingest a document into the RAG index."""
    return await rag_service.ingest_document(title=payload.title, content=payload.content)


@router.get("/stats")
async def index_stats() -> dict[str, int]:
    """Return indexed document and chunk counts."""
    return rag_service.get_stats()