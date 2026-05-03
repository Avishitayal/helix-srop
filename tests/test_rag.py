from app.rag.retriever import (
    search_docs,
)


def test_search_docs_returns_results():

    results = search_docs(
        "rotate deploy key",
        k=3,
    )

    assert len(results) > 0

    for result in results:

        assert result["chunk_id"]

        assert (
            0 <= result["score"] <= 1
        )