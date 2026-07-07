# GenAI-Agentic-Systems

## GenAI & Agentic Systems: The Cutting Edge

Move beyond basic API wrappers and build systems that orchestrate multi-step workflows, coordinate specialized agents, and reason over complex tasks.

This repository is a blueprint for building production-ready GenAI and agentic systems that go beyond single-prompt interactions.

## 1. Multi-Agent Collaborative System

Build an autonomous system where multiple specialized agents collaborate to solve a complex query.

### Example Roles
- Researcher agent: gathers facts, searches tools, and collects evidence.
- Writer agent: composes structured reports, summaries, or deliverables.
- Critic agent: evaluates quality, flags missing information, and suggests improvements.

### Suggested Stack
- Frameworks: CrewAI, LangGraph, AutoGen
- Tools: web search, document retrieval, calculators, file access, APIs
- Memory: short-term state + long-term task memory

### What to Implement
- Define agent roles and responsibilities clearly.
- Create a shared task planner or workflow orchestrator.
- Enable agents to hand off work between one another.
- Add guardrails for verification, retries, and escalation.

### Outcome
A system that can break down difficult problems into smaller tasks and coordinate them intelligently.

## 2. Production-Grade RAG Pipeline with Hybrid Search & Reranking

Build a Retrieval-Augmented Generation pipeline that provides accurate, grounded answers from domain-specific knowledge.

### Core Features
- Chunk optimization for better retrieval quality
- Hybrid search combining dense and sparse retrieval
- Cross-encoder reranking to improve top-k relevance
- Vector storage using Chroma, Qdrant, or Pgvector

### Suggested Architecture
- Document ingestion and preprocessing
- Chunking and metadata enrichment
- Embedding generation
- Vector indexing and search
- Hybrid retrieval and reranking
- Prompt construction and answer generation

### Advanced Enhancements
- Query rewriting and expansion
- Metadata filtering by source, date, or document type
- Citation generation for trustworthy responses
- Evaluation set for precision, recall, and faithfulness

### Outcome
A robust RAG system that is much more accurate and reliable than a naive document search setup.

## 3. Custom Model Context Protocol (MCP) Server

Implement an MCP server that exposes local databases, internal APIs, or custom tools to open-source or proprietary LLMs.

### Why It Matters
MCP enables agents and models to interact with real-world tools in a structured way, making them more useful in production environments.

### Possible Tool Integrations
- Internal company APIs
- SQL or NoSQL databases
- File systems and document stores
- Custom business logic services
- Authentication-backed tools

### What to Build
- A server that exposes tool endpoints in a structured protocol
- Clear tool schemas and descriptions
- Secure access controls and logging
- Error handling and observability for production use

### Outcome
A flexible infrastructure layer that lets LLM-based systems safely use enterprise tools and data.

## Suggested Project Roadmap

1. Start with a simple multi-agent workflow.
2. Add retrieval and grounding with a RAG pipeline.
3. Introduce MCP tooling to connect agents to real systems.
4. Harden the stack with evaluation, monitoring, and observability.

## Recommended Learning Focus

- Agent orchestration and planning
- Retrieval quality and evaluation
- Tool calling and function execution
- Memory, state handling, and long-running workflows
- Production deployment and safety practices

## Next Step

Choose one of these paths and build it end-to-end with clear architecture, code, and evaluation criteria. The most valuable systems combine orchestration, retrieval, and tool use into a single coherent experience.

## Runnable Starter Example

A lightweight multi-agent workflow is now included as a starting point.

### Run the workflow

```bash
PYTHONPATH=src python -c "from genai_agentic_systems.workflow import MultiAgentWorkflow; print(MultiAgentWorkflow().run('Benefits of AI agents'))"
```

### Run the tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

This starter demonstrates three agent roles in sequence: research, drafting, and critique.

## RAG Starter

A simple retrieval-augmented generation pipeline is now included to ground responses in a small in-memory document store.

### Example usage

```bash
PYTHONPATH=src python -c "from genai_agentic_systems.rag import SimpleRAGPipeline; pipeline = SimpleRAGPipeline.from_texts(['Large language models can reason over documents and answer questions.', 'Retrieval-Augmented Generation improves accuracy by grounding responses in retrieved context.']); print(pipeline.answer('How does RAG improve accuracy?'))"
```

## MCP-Style Tool Server

A lightweight MCP-style server is included to demonstrate how agents can register and invoke tools.

### Example usage

```bash
PYTHONPATH=src python -c "from genai_agentic_systems.mcp_server import SimpleMCPServer; server = SimpleMCPServer(); server.register_tool('echo', lambda text: f'echo:{text}'); print(server.call_tool('echo', 'hello'))"
```

## End-to-End Demo

The project now includes a simple integrated demo that combines the workflow, RAG pipeline, and MCP-style tool server into one flow.

### Example usage

```bash
PYTHONPATH=src python -c "from genai_agentic_systems.demo import AgenticSystemDemo; print(AgenticSystemDemo().run('How does RAG improve accuracy?'))"
```