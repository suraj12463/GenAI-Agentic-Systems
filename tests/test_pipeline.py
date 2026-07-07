from genai_agentic_systems.pipeline import HybridPipeline


def test_hybrid_pipeline_query() -> None:
    pipeline = HybridPipeline(["Hybrid search helps with retrieval.", "Embeddings map text to vectors."])
    results = pipeline.query("retrieval")
    assert len(results) >= 1


def test_hybrid_pipeline_explain() -> None:
    pipeline = HybridPipeline(["Test document."])
    explanation = pipeline.explain("test")
    assert "HybridPipeline retrieved" in explanation
