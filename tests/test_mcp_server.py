import unittest

from src.genai_agentic_systems.mcp_server import SimpleMCPServer


class SimpleMCPServerTests(unittest.TestCase):
    def test_server_registers_and_executes_tools(self):
        server = SimpleMCPServer()
        server.register_tool("echo", lambda text: f"echo:{text}")
        server.register_tool("add", lambda a, b: a + b)

        self.assertIn("echo", server.list_tools())
        self.assertIn("add", server.list_tools())
        self.assertEqual(server.call_tool("echo", "hello"), "echo:hello")
        self.assertEqual(server.call_tool("add", 2, 3), 5)


if __name__ == "__main__":
    unittest.main()
