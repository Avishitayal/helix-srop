from pathlib import Path


def chunk_text(
    text: str,
    chunk_size: int = 800,
    chunk_overlap: int = 100,
) -> list[str]:

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - chunk_overlap

    return chunks


def load_markdown_files(
    docs_path: str,
) -> list[tuple[str, str]]:

    documents = []

    path = Path(docs_path)

    for file_path in path.glob("*.md"):

        content = file_path.read_text(
            encoding="utf-8"
        )

        documents.append(
            (
                file_path.name,
                content,
            )
        )

    return documents