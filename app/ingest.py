from pathlib import Path
import chromadb
import httpx
from app.config import settings


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Generate vector embeddings for i/p texts using Ollama model."""
    base = settings.llm_base_url.removesuffix("/v1").rstrip("/")
    response = httpx.post(
        f"{base}/api/embed",
        json={"model": settings.embedding_model, "input": texts},
        timeout=60.0,
    )
    response.raise_for_status()
    return response.json()["embeddings"]


def ingest_docs(docs_dir: str = "fixtures/docs") -> int:
    """Embed text/Markdown/log files from docs_dir and upsert them into Chroma."""
    files = sorted(
        p for p in Path(docs_dir).rglob("*")
        if p.is_file() and p.suffix.lower() in {".md", ".txt", ".log"}
    )
    if not files:
        return 0

    ids = [str(p.relative_to(docs_dir)) for p in files]
    docs = [p.read_text(encoding="utf-8") for p in files]
    embeddings = embed_texts(docs)

    client = chromadb.HttpClient(
        host=settings.chroma_host,
        port=settings.chroma_port,
        tenant=settings.chroma_tenant,
        database=settings.chroma_database,
    )
    collection = client.get_or_create_collection(name=settings.chroma_collection)
    collection.upsert(ids=ids, documents=docs, embeddings=embeddings)
    return len(docs)
