from __future__ import annotations

from typing import Any, Dict


class ExtensionManager:
    """A small manager for optional system extensions."""

    def __init__(self) -> None:
        self._extensions: Dict[str, Any] = {}

    def add_extension(self, name: str, extension: Any) -> None:
        self._extensions[name] = extension

    def get_extension(self, name: str) -> Any:
        return self._extensions[name]

    def list_extensions(self) -> list[str]:
        return list(self._extensions)
