import re
from uuid import uuid4

from app.core.config import get_settings
from app.schemas.rag import (
    DocumentDetail,
    DocumentSummary,
    IngestResponse,
    QueryResponse,
    SourceDocument,
    StatsResponse,
)
from app.utils.text_splitter import chunk_text


def _tokenize(text: str) -> set[str]:
    """Extract lowercase alphanumeric tokens for simple lexical matching."""
    return set(re.findall(r"[a-z0-9]+", text.lower()))


class RAGService:
    """Service layer for retrieval-augmented generation workflows."""

    def __init__(self) -> None:
        self._documents: list[dict[str, str]] = []
        self._chunks: list[dict[str, str]] = []

    async def ingest_document(self, title: str, content: str) -> IngestResponse:
        """Chunk and store a document in the in-memory index."""
        settings = get_settings()
        doc_id = str(uuid4())
        self._documents.append({"id": doc_id, "title": title, "content": content})

        chunks = chunk_text(
            content,
            chunk_size=settings.CHUNK_SIZE,
            overlap=settings.CHUNK_OVERLAP,
        )
        for chunk in chunks:
            self._chunks.append({"doc_id": doc_id, "title": title, "text": chunk})

        return IngestResponse(
            document_id=doc_id,
            status="indexed",
            chunks_indexed=len(chunks),
        )

    async def answer_query(
        self, query: str, top_k: int = 3, min_score: float = 0.0
    ) -> QueryResponse:
        """Retrieve top-k matching chunks above min_score and synthesize a grounded response."""
        query_tokens = _tokenize(query)
        scored: list[tuple[float, dict[str, str]]] = []

        if query_tokens:
            for chunk in self._chunks:
                chunk_tokens = _tokenize(chunk["text"])
                if not chunk_tokens:
                    continue
                overlap = len(query_tokens & chunk_tokens)
                if overlap > 0:
                    score = round(overlap / len(query_tokens), 4)
                    if score >= min_score:
                        scored.append((score, chunk))

        scored.sort(key=lambda item: item[0], reverse=True)
        top_matches = scored[:top_k]

        sources = [
            SourceDocument(
                id=chunk["doc_id"],
                title=chunk["title"],
                score=score,
                snippet=chunk["text"][:200],
            )
            for score, chunk in top_matches
        ]

        if not sources:
            answer = "No relevant context found in the index for your query."
        else:
            combined = " ".join(src.snippet for src in sources)
            answer = f"Based on indexed documents: {combined}"

        return QueryResponse(query=query, answer=answer, sources=sources)

    def get_stats(self) -> StatsResponse:
        """Return counts of indexed documents and chunks."""
        return StatsResponse(
            documents=len(self._documents),
            chunks=len(self._chunks),
        )

    def list_documents(self) -> list[DocumentSummary]:
        """Return summaries of all indexed documents."""
        chunk_counts: dict[str, int] = {}
        for chunk in self._chunks:
            doc_id = chunk["doc_id"]
            chunk_counts[doc_id] = chunk_counts.get(doc_id, 0) + 1

        return [
            DocumentSummary(
                id=doc["id"],
                title=doc["title"],
                chunk_count=chunk_counts.get(doc["id"], 0),
            )
            for doc in self._documents
        ]

    def get_document(self, document_id: str) -> DocumentDetail | None:
        """Retrieve a single indexed document by ID, or None if not found."""
        for doc in self._documents:
            if doc["id"] == document_id:
                count = sum(1 for c in self._chunks if c["doc_id"] == document_id)
                return DocumentDetail(
                    id=doc["id"],
                    title=doc["title"],
                    chunk_count=count,
                    content=doc["content"],
                )
        return None

    def delete_document(self, document_id: str) -> bool:
        """Delete a document and its chunks by ID. Returns True if found."""
        before = len(self._documents)
        self._documents = [doc for doc in self._documents if doc["id"] != document_id]
        if len(self._documents) == before:
            return False
        self._chunks = [c for c in self._chunks if c["doc_id"] != document_id]
        return True

    def clear_index(self) -> int:
        """Remove all documents and chunks from the index. Returns cleared document count."""
        count = len(self._documents)
        self._documents.clear()
        self._chunks.clear()
        return count
