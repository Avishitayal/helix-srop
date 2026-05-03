from app.rag.retriever import (
    search_docs,
)


def search_docs_tool(
    query: str,
    k: int = 3,
):
    """
    Search Helix documentation.
    """

    results = search_docs(
        query=query,
        k=k,
    )

    formatted_results = []

    for result in results:

        formatted_results.append(
            {
                "chunk_id": (
                    result["chunk_id"]
                ),

                "score": (
                    result["score"]
                ),

                "metadata": (
                    result["metadata"]
                ),
            }
        )

    return {
        "query": query,
        "results": formatted_results,
    }