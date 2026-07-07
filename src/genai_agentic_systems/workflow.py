from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class AgentResult:
    name: str
    output: str


class MultiAgentWorkflow:
    """A lightweight multi-agent workflow for demonstration purposes."""

    def __init__(self) -> None:
        self._agents = {
            "researcher": self._research,
            "writer": self._write,
            "critic": self._critique,
        }

    def run(self, query: str) -> Dict[str, str]:
        research = self._agents["researcher"](query)
        draft = self._agents["writer"](research)
        critique = self._agents["critic"](draft)

        return {
            "query": query,
            "research": research,
            "draft": draft,
            "critique": critique,
            "status": "completed",
        }

    def _research(self, query: str) -> str:
        return f"Research summary for '{query}': gather evidence, define context, and identify key themes."

    def _write(self, research: str) -> str:
        return f"Draft response based on research: {research}"

    def _critique(self, draft: str) -> str:
        return f"Critique: {draft} Improve clarity, include supporting details, and ensure accuracy."
