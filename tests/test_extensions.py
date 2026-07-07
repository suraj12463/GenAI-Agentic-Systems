from genai_agentic_systems.extensions import ExtensionManager


def test_extension_manager_add_and_get_extension() -> None:
    manager = ExtensionManager()
    manager.add_extension("logger", {"enabled": True})
    assert manager.get_extension("logger") == {"enabled": True}


def test_extension_manager_list_extensions() -> None:
    manager = ExtensionManager()
    manager.add_extension("logger", {})
    assert manager.list_extensions() == ["logger"]
