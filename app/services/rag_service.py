from uuid import uuid4

from app.schemas.rag import IngestResponse, QueryResponse


class RAGService:
    """Service layer for retrieval-augmented generation workflows."""

    def __init__(self) -> None:
        self._documents: list[dict[str, str]] = []

    async def ingest_document(self, title: str, content: str) -> IngestResponse:
        """Store a document in the in-memory index."""
        doc_id = str(uuid4())
        self._documents.append({"id": doc_id, "title": title, "content": content})
        return IngestResponse(document_id=doc_id, status="indexed")

    async def answer_query(self, query: str, top_k: int = 3) -> QueryResponse:
        """Process a user query and return a structured response."""
        return QueryResponse(
            query=query,
            answer="RAG pipeline is initialized. Connect a vector store and LLM to generate answers.",
            sources=[],
        )
