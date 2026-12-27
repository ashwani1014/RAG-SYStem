from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert data["docs"] == "/docs"


def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "rag-system"}


def test_service_info():
    response = client.get("/api/v1/info")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "RAG-SYStem"
    assert data["version"] == "0.1.0"


def test_readiness_check():
    response = client.get("/api/v1/ready")
    assert response.status_code == 200
    assert response.json() == {"ready": True, "service": "rag-system"}


def test_rag_query():
    response = client.post("/api/v1/query", json={"query": "What is RAG?", "top_k": 3})
    assert response.status_code == 200
    data = response.json()
    assert data["query"] == "What is RAG?"
    assert "answer" in data
    assert isinstance(data["sources"], list)


def test_ingest_document():
    response = client.post(
        "/api/v1/ingest",
        json={"title": "Intro", "content": "RAG combines retrieval with generation."},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "indexed"
    assert data["chunks_indexed"] >= 1
    assert "document_id" in data


def test_rag_query_retrieves_ingested_context():
    client.post(
        "/api/v1/ingest",
        json={"title": "FastAPI Guide", "content": "FastAPI is a modern web framework for Python APIs."},
    )
    response = client.post("/api/v1/query", json={"query": "What is FastAPI?", "top_k": 2})
    assert response.status_code == 200
    data = response.json()
    assert len(data["sources"]) >= 1
    assert data["sources"][0]["score"] > 0


def test_index_stats():
    response = client.get("/api/v1/stats")
    assert response.status_code == 200
    data = response.json()
    assert "documents" in data
    assert "chunks" in data
