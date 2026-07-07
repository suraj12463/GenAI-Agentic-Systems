from __future__ import annotations

from typing import List

from .utils import normalize_text


class Retriever:
    """A simple retrieval component that ranks passages by token overlap."""

    def __init__(self, corpus: List[str]) -> None:
        self.corpus = [normalize_text(text) for text in corpus]

    def retrieve(self, query: str, top_k: int = 3) -> List[str]:
        query_tokens = set(normalize_text(query).split())
        scored = []

        for document in self.corpus:
            document_tokens = set(document.split())
            overlap = len(query_tokens & document_tokens)
            scored.append((overlap, document))

        scored.sort(key=lambda item: item[0], reverse=True)
        return [document for score, document in scored[:top_k] if score > 0]
