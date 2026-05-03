import chromadb

from chromadb.config import Settings


chroma_client = chromadb.PersistentClient(
    path="./chroma_db",
    settings=Settings(
        anonymized_telemetry=False,
    ),
)


collection = chroma_client.get_or_create_collection(
    name="helix_docs",
)