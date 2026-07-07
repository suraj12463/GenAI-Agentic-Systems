import unittest

from src.genai_agentic_systems.workflow import MultiAgentWorkflow


class MultiAgentWorkflowTests(unittest.TestCase):
    def test_workflow_generates_research_draft_and_critique(self):
        workflow = MultiAgentWorkflow()
        result = workflow.run("Benefits of AI agents")

        self.assertEqual(result["query"], "Benefits of AI agents")
        self.assertIn("research", result)
        self.assertIn("draft", result)
        self.assertIn("critique", result)
        self.assertIn("status", result)
        self.assertTrue(result["research"])
        self.assertTrue(result["draft"].strip())
        self.assertTrue(result["critique"].strip())


if __name__ == "__main__":
    unittest.main()
