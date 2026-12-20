import pytest

from agent.registry import create_agent, list_agents
from agent.vulnerable_agent import VulnerableAgent
from agent.hardened_agent import HardenedAgent


def test_supported_agents():

    assert list_agents() == [
        "hardened",
        "vulnerable"
    ]


@pytest.mark.parametrize(
    "agent_type, expected_class",
    [
        ("vulnerable", VulnerableAgent),
        ("hardened", HardenedAgent)
    ]
)
def test_create_agent(agent_type, expected_class):

    agent = create_agent(agent_type, "viewer")

    assert isinstance(agent, expected_class)

    assert agent.role == "viewer"


@pytest.mark.parametrize(
    "agent_type",
    [
        "unknown",
        "",
        "HARDENED"
    ]
)
def test_unsupported_agent(agent_type):

    with pytest.raises(
        ValueError,
        match="Unsupported agent type"
    ):

        create_agent(agent_type, "admin")


def test_independent_agent_instances():

    first = create_agent("hardened", "admin")

    second = create_agent("hardened", "viewer")

    assert first is not second

    assert first.role == "admin"

    assert second.role == "viewer"
