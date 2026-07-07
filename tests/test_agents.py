from genai_agentic_systems.agents import CriticAgent, ResearcherAgent, WriterAgent


def test_researcher_agent_act() -> None:
    agent = ResearcherAgent()
    assert "Researcher collected facts" in agent.act("AI agents")


def test_writer_agent_act() -> None:
    agent = WriterAgent()
    assert "Writer drafted a response" in agent.act("facts and context")


def test_critic_agent_act() -> None:
    agent = CriticAgent()
    assert "Critic reviewed the draft" in agent.act("a draft")
