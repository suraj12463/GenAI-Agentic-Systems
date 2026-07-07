from __future__ import annotations

from typing import Any, Callable, Dict, List


class SimpleMCPServer:
    """A lightweight MCP-style server for registering and calling tools."""

    def __init__(self) -> None:
        self._tools: Dict[str, Callable[..., Any]] = {}

    def register_tool(self, name: str, func: Callable[..., Any]) -> None:
        self._tools[name] = func

    def list_tools(self) -> List[str]:
        return sorted(self._tools.keys())

    def call_tool(self, name: str, *args: Any, **kwargs: Any) -> Any:
        if name not in self._tools:
            raise KeyError(f"Tool '{name}' is not registered")
        return self._tools[name](*args, **kwargs)
