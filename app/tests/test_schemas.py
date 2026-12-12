
import pytest

from pydantic import ValidationError

from app.schemas.queries import QuerySchema


def test_valid_query():

    query = QuerySchema(
        question="What is RAG?",
        tenant_id="company_101",
        top_k=5
    )

    assert query.top_k == 5
    assert query.question == "What is RAG?"


def test_empty_question():

    with pytest.raises(ValidationError):

        QuerySchema(
            question="",
            tenant_id="company_101",
            top_k=5
        )


def test_invalid_top_k():

    with pytest.raises(ValidationError):

        QuerySchema(
        question="What is RAG?",
        tenant_id="company_101",
        top_k=100
        )
