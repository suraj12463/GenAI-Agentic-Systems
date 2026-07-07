from genai_agentic_systems.tools import ToolRegistry


def test_tool_registry_register_and_call() -> None:
    registry = ToolRegistry()
    registry.register("upper", lambda text: text.upper())
    assert registry.call("upper", "hello") == "HELLO"


def test_tool_registry_list_tools() -> None:
    registry = ToolRegistry()
    registry.register("a", lambda: None)
    assert registry.list_tools() == ["a"]
