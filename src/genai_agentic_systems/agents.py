from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class Agent(Protocol):
    def act(self, prompt: str) -> str:
        ...


@dataclass
class ResearcherAgent:
    name: str = "researcher"

    def act(self, prompt: str) -> str:
        return f"Researcher collected facts and context for '{prompt}'."


@dataclass
class WriterAgent:
    name: str = "writer"

    def act(self, prompt: str) -> str:
        return f"Writer drafted a response based on research: {prompt}."


@dataclass
class CriticAgent:
    name: str = "critic"

    def act(self, prompt: str) -> str:
        return f"Critic reviewed the draft and suggested improvements for: {prompt}."
