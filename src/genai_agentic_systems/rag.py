from __future__ import annotations

from typing import List, Dict
import re


class SimpleRAGPipeline:
    """A lightweight retrieval-augmented generation pipeline for demos and tests."""

    def __init__(self, documents: List[str]) -> None:
        self.documents = documents

    @classmethod
    def from_texts(cls, texts: List[str]) -> "SimpleRAGPipeline":
        return cls(documents=[text.strip() for text in texts if text and text.strip()])

    def retrieve(self, query: str, top_k: int = 3) -> List[str]:
        query_terms = set(re.findall(r"\w+", query.lower()))
        scored: List[tuple[int, str]] = []

        for document in self.documents:
            document_terms = set(re.findall(r"\w+", document.lower()))
            overlap = len(query_terms & document_terms)
            scored.append((overlap, document))

        scored.sort(key=lambda item: item[0], reverse=True)
        return [document for _, document in scored[:top_k] if _ > 0] or [self.documents[0]]

    def answer(self, query: str) -> str:
        context = self.retrieve(query)
        joined_context = " ".join(context)
        return (
            f"Based on the retrieved context, {query} is addressed by the following information: "
            f"{joined_context}"
        )
