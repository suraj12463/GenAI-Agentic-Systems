from __future__ import annotations

from typing import List


class EmbeddingModel:
    """A lightweight embedding model placeholder."""

    def embed(self, text: str) -> List[float]:
        return [float(len(word)) for word in text.split()]

    def similarity(self, vector_a: List[float], vector_b: List[float]) -> float:
        return sum(a * b for a, b in zip(vector_a, vector_b))
