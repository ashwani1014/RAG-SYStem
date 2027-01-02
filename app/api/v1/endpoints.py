from fastapi import APIRouter, HTTPException, status

from app.core.config import get_settings
from app.schemas.rag import (
    ClearIndexResponse,
    DeleteResponse,
    DocumentDetail,
    DocumentSummary,
    IngestRequest,
    IngestResponse,
    QueryRequest,
    QueryResponse,
    StatsResponse,
)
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
    return InfoResponse(
        name=settings.APP_NAME,
        version=settings.APP_VERSION,
        environment=settings.ENVIRONMENT,
    )


@router.get("/ready", response_model=ReadyResponse)
async def readiness_check() -> ReadyResponse:
    """Return service readiness status."""
    return ReadyResponse(ready=True, service="rag-system")


@router.post("/query", response_model=QueryResponse)
async def query_rag(payload: QueryRequest) -> QueryResponse:
    """Handle a RAG query request."""
    return await rag_service.answer_query(
        query=payload.query,
        top_k=payload.top_k,
        min_score=payload.min_score,
    )


@router.post("/ingest", response_model=IngestResponse)
async def ingest_document(payload: IngestRequest) -> IngestResponse:
    """Ingest a document into the RAG index."""
    return await rag_service.ingest_document(title=payload.title, content=payload.content)


@router.get("/stats", response_model=StatsResponse)
async def index_stats() -> StatsResponse:
    """Return indexed document and chunk counts."""
    return rag_service.get_stats()


@router.get("/documents", response_model=list[DocumentSummary])
async def list_documents() -> list[DocumentSummary]:
    """List all indexed documents."""
    return rag_service.list_documents()


@router.get("/documents/{document_id}", response_model=DocumentDetail)
async def get_document(document_id: str) -> DocumentDetail:
    """Retrieve a single indexed document by ID."""
    doc = rag_service.get_document(document_id)
    if doc is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Document '{document_id}' not found",
        )
    return doc


@router.delete("/documents/{document_id}", response_model=DeleteResponse)
async def delete_document(document_id: str) -> DeleteResponse:
    """Delete an indexed document by ID."""
    if not rag_service.delete_document(document_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Document '{document_id}' not found",
        )
    return DeleteResponse(deleted=True, document_id=document_id)


@router.delete("/documents", response_model=ClearIndexResponse)
async def clear_documents() -> ClearIndexResponse:
    """Clear all indexed documents and chunks."""
    cleared = rag_service.clear_index()
    return ClearIndexResponse(cleared_documents=cleared)