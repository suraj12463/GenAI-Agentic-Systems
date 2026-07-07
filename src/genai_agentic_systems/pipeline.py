from __future__ import annotations

from typing import List

from .embeddings import EmbeddingModel
from .retrieval import Retriever


class HybridPipeline:
    """A small hybrid pipeline combining embeddings and retrieval."""

    def __init__(self, documents: List[str]) -> None:
        self.embeddings = EmbeddingModel()
        self.retriever = Retriever(documents)
        self.document_vectors = [self.embeddings.embed(doc) for doc in documents]

    def query(self, query: str, top_k: int = 2) -> List[str]:
        _ = self.embeddings.embed(query)
        return self.retriever.retrieve(query, top_k=top_k)

    def explain(self, query: str) -> str:
        results = self.query(query)
        return f"HybridPipeline retrieved {len(results)} documents for query '{query}'."
