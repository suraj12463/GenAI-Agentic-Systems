from __future__ import annotations

from typing import Dict

from .mcp_server import SimpleMCPServer
from .rag import SimpleRAGPipeline
from .workflow import MultiAgentWorkflow


class AgenticSystemDemo:
    """A simple demo that integrates workflow, RAG, and MCP-style tools."""

    def __init__(self) -> None:
        self.workflow = MultiAgentWorkflow()
        self.rag = SimpleRAGPipeline.from_texts(
            [
                "Large language models can reason over documents and answer questions.",
                "Retrieval-Augmented Generation improves accuracy by grounding responses in retrieved context.",
                "Model Context Protocol helps connect agents to tools and data sources.",
            ]
        )
        self.server = SimpleMCPServer()
        self.server.register_tool("echo", lambda text: f"echo:{text}")

    def run(self, query: str) -> Dict[str, str]:
        workflow_result = self.workflow.run(query)
        rag_answer = self.rag.answer(query)
        tool_result = self.server.call_tool("echo", query)

        return {
            "query": query,
            "workflow": workflow_result["draft"],
            "rag_answer": rag_answer,
            "tool_result": tool_result,
            "status": "completed",
        }
