from __future__ import annotations

from typing import Any, Callable, Dict, Iterable, List


class ToolRegistry:
    """A registry for lightweight tool functions used by agents."""

    def __init__(self) -> None:
        self._tools: Dict[str, Callable[..., Any]] = {}

    def register(self, name: str, func: Callable[..., Any]) -> None:
        self._tools[name] = func

    def list_tools(self) -> List[str]:
        return sorted(self._tools.keys())

    def call(self, name: str, *args: Any, **kwargs: Any) -> Any:
        if name not in self._tools:
            raise KeyError(f"Tool '{name}' is not registered")
        return self._tools[name](*args, **kwargs)

    def available_tools(self) -> Iterable[str]:
        return self._tools.keys()
