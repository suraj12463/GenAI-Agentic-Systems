from genai_agentic_systems.retrieval import Retriever


def test_retriever_retrieve_matches_query() -> None:
    retriever = Retriever(["The agent system is powerful.", "A useful retrieval feature."])
    results = retriever.retrieve("agent system")
    assert "the agent system is powerful" in results[0]


def test_retriever_retrieve_empty_query() -> None:
    retriever = Retriever(["Text document."])
    assert retriever.retrieve("unknown query") == []
