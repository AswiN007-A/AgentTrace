from typing import Protocol

from agent.vulnerable_agent import VulnerableAgent
from agent.hardened_agent import HardenedAgent


class AgentProtocol(Protocol):

    def run(self, document_id: str) -> dict:
        ...


AGENT_REGISTRY = {
    "vulnerable": VulnerableAgent,
    "hardened": HardenedAgent
}


def list_agents() -> list[str]:
    return sorted(AGENT_REGISTRY.keys())


def create_agent(
    agent_type: str,
    role: str
) -> AgentProtocol:

    agent_class = AGENT_REGISTRY.get(agent_type)

    if agent_class is None:
        raise ValueError("Unsupported agent type")

    return agent_class(role)
