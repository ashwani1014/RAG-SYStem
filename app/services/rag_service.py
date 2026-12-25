from app.schemas.rag import QueryResponse


class RAGService:
    """Service layer for retrieval-augmented generation workflows."""

    async def answer_query(self, query: str, top_k: int = 3) -> QueryResponse:
        """Process a user query and return a structured response."""
        return QueryResponse(
            query=query,
            answer="RAG pipeline is initialized. Connect a vector store and LLM to generate answers.",
            sources=[],
        )
