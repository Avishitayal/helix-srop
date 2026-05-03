from app.rag.vector_store import (
    collection,
)


def normalize_score(
    distance: float,
) -> float:
    """
    Convert Chroma distance
    into similarity score [0, 1].
    """

    similarity = 1 / (1 + distance)

    return round(similarity, 4)


def search_docs(
    query: str,
    k: int = 3,
):

    results = collection.query(
        query_texts=[query],
        n_results=k,
    )

    documents = []

    ids = results["ids"][0]

    metadatas = results["metadatas"][0]

    distances = results["distances"][0]

    for (
        chunk_id,
        metadata,
        distance,
    ) in zip(
        ids,
        metadatas,
        distances,
    ):

        documents.append(
            {
                "chunk_id": chunk_id,

                "score": normalize_score(
                    distance
                ),

                "metadata": metadata,
            }
        )

    return documents