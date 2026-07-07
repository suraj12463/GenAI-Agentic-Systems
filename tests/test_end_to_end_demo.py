import unittest

from src.genai_agentic_systems.demo import AgenticSystemDemo


class AgenticSystemDemoTests(unittest.TestCase):
    def test_demo_combines_workflow_rag_and_mcp_tools(self):
        demo = AgenticSystemDemo()
        result = demo.run("How does RAG improve accuracy?")

        self.assertIn("query", result)
        self.assertIn("workflow", result)
        self.assertIn("rag_answer", result)
        self.assertIn("tool_result", result)
        self.assertIn("status", result)
        self.assertEqual(result["status"], "completed")
        self.assertIn("accuracy", result["rag_answer"].lower())
        self.assertIn("echo:", result["tool_result"])


if __name__ == "__main__":
    unittest.main()
