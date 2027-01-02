from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    """Request schema for RAG query endpoint."""

    query: str = Field(..., min_length=1, description="User question or search query")
    top_k: int = Field(default=3, ge=1, le=20, description="Number of context chunks to retrieve")
    min_score: float = Field(default=0.0, ge=0.0, le=1.0, description="Minimum relevance score threshold")


class SourceDocument(BaseModel):
    """Metadata for a retrieved source document."""

    id: str
    title: str
    score: float
    snippet: str


class QueryResponse(BaseModel):
    """Response schema for RAG query endpoint."""

    query: str
    answer: str
    sources: list[SourceDocument] = []


class IngestRequest(BaseModel):
    """Request schema for ingesting a document."""

    title: str = Field(..., min_length=1, description="Document title")
    content: str = Field(..., min_length=1, description="Document text content")


class IngestResponse(BaseModel):
    """Response schema for document ingestion."""

    document_id: str
    status: str
    chunks_indexed: int


class DocumentSummary(BaseModel):
    """Summary metadata for an indexed document."""

    id: str
    title: str
    chunk_count: int = 0


class DocumentDetail(DocumentSummary):
    """Detailed view of an indexed document including its content."""

    content: str


class StatsResponse(BaseModel):
    """Response schema for index statistics."""

    documents: int
    chunks: int


class DeleteResponse(BaseModel):
    """Response schema for deleting a single document."""

    deleted: bool
    document_id: str


class ClearIndexResponse(BaseModel):
    """Response schema for clearing the entire index."""

    cleared_documents: int
