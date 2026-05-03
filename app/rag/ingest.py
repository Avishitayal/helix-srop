import argparse
import hashlib

from app.rag.chunking import (
    chunk_text,
    load_markdown_files,
)

from app.rag.vector_store import (
    collection,
)


def generate_chunk_id(
    file_name: str,
    chunk_index: int,
    chunk_text_value: str,
) -> str:

    raw = (
        f"{file_name}:"
        f"{chunk_index}:"
        f"{chunk_text_value}"
    )

    return hashlib.md5(
        raw.encode()
    ).hexdigest()


def ingest_documents(
    docs_path: str,
) -> None:

    documents = load_markdown_files(
        docs_path
    )

    total_chunks = 0

    for file_name, content in documents:

        chunks = chunk_text(content)

        for index, chunk in enumerate(
            chunks
        ):

            chunk_id = (
                generate_chunk_id(
                    file_name=file_name,
                    chunk_index=index,
                    chunk_text_value=chunk,
                )
            )

            collection.upsert(
                ids=[chunk_id],
                documents=[chunk],
                metadatas=[
                    {
                        "source": file_name,
                        "chunk_index": index,
                    }
                ],
            )

            total_chunks += 1

    print(
        f"Successfully ingested "
        f"{total_chunks} chunks"
    )


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--path",
        required=True,
    )

    args = parser.parse_args()

    ingest_documents(
        docs_path=args.path
    )