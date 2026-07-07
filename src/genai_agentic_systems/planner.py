from __future__ import annotations

from typing import Dict, List


class TaskPlanner:
    """A simple task planner that breaks a query into discrete steps."""

    def plan(self, query: str) -> List[Dict[str, str]]:
        if not query or not query.strip():
            return []

        steps = [part.strip() for part in query.split("and") if part.strip()]
        return [
            {"step": index + 1, "instruction": step}
            for index, step in enumerate(steps)
        ]

    def summarize(self, tasks: List[Dict[str, str]]) -> str:
        if not tasks:
            return "No tasks generated."
        return " then ".join(task["instruction"] for task in tasks)
