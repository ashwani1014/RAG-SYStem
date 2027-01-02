from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_and_delete_document():
    ingest_res = client.post(
        "/api/v1/ingest",
        json={"title": "Temp Doc", "content": "Temporary content for deletion test."},
    )
    assert ingest_res.status_code == 200
    doc_id = ingest_res.json()["document_id"]

    list_res = client.get("/api/v1/documents")
    assert list_res.status_code == 200
    assert any(doc["id"] == doc_id and doc["chunk_count"] >= 1 for doc in list_res.json())

    del_res = client.delete(f"/api/v1/documents/{doc_id}")
    assert del_res.status_code == 200
    assert del_res.json()["deleted"] is True

    missing_res = client.delete(f"/api/v1/documents/{doc_id}")
    assert missing_res.status_code == 404


def test_clear_index():
    client.post(
        "/api/v1/ingest",
        json={"title": "Doc A", "content": "Content A for clear index test."},
    )
    clear_res = client.delete("/api/v1/documents")
    assert clear_res.status_code == 200
    assert clear_res.json()["cleared_documents"] >= 1

    stats_res = client.get("/api/v1/stats")
    assert stats_res.status_code == 200
    assert stats_res.json() == {"documents": 0, "chunks": 0}


def test_query_min_score_filtering():
    client.post(
        "/api/v1/ingest",
        json={"title": "Python", "content": "Python is a high-level programming language."},
    )
    res = client.post(
        "/api/v1/query",
        json={"query": "unrelated quantum physics topic", "top_k": 3, "min_score": 0.9},
    )
    assert res.status_code == 200
    assert res.json()["sources"] == []


def test_get_document_by_id():
    ingest_res = client.post(
        "/api/v1/ingest",
        json={"title": "Detail Doc", "content": "Detailed document content."},
    )
    doc_id = ingest_res.json()["document_id"]

    get_res = client.get(f"/api/v1/documents/{doc_id}")
    assert get_res.status_code == 200
    data = get_res.json()
    assert data["id"] == doc_id
    assert data["title"] == "Detail Doc"
    assert data["content"] == "Detailed document content."

    missing_res = client.get("/api/v1/documents/non-existent-id")
    assert missing_res.status_code == 404
