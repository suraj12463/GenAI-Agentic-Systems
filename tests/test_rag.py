import unittest

from src.genai_agentic_systems.rag import SimpleRAGPipeline


class SimpleRAGPipelineTests(unittest.TestCase):
    def test_pipeline_retrieves_relevant_context_and_generates_answer(self):
        pipeline = SimpleRAGPipeline.from_texts(
            [
                "Large language models can reason over documents and answer questions.",
                "Retrieval-Augmented Generation improves accuracy by grounding responses in retrieved context.",
                "Model Context Protocol helps connect agents to tools and data sources.",
            ]
        )

        result = pipeline.answer("How does RAG improve accuracy?")

        self.assertIn("retrieved context", result.lower())
        self.assertIn("accuracy", result.lower())
        self.assertGreaterEqual(len(result), 20)


if __name__ == "__main__":
    unittest.main()
