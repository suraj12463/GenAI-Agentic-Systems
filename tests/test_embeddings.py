from genai_agentic_systems.embeddings import EmbeddingModel


def test_embedding_model_embed_length() -> None:
    model = EmbeddingModel()
    vector = model.embed("hello world")
    assert vector == [5.0, 5.0]


def test_embedding_model_similarity() -> None:
    model = EmbeddingModel()
    similarity = model.similarity([1.0, 2.0], [3.0, 4.0])
    assert similarity == 11.0
