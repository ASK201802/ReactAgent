import pytest
from lib.agent.langchain_setup import LangchainSetup
from data.prompt_data import SYSTEM_PROMPT, HUMAN_PROMPT


@pytest.fixture
def agent():
    """Create and return a LangchainSetup instance."""
    return LangchainSetup()


@pytest.fixture
def messages():
    """Build the messages list from system and human prompts."""
    return [SYSTEM_PROMPT, HUMAN_PROMPT]


def test_run_agent(agent, messages):
    """Test that run_agent returns a non-empty string response."""
    result = agent.run_agent(messages)
    assert result is not None
    assert isinstance(result, str)
    assert len(result) > 0
