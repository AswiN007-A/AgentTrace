
# Intentionally vulnerable simulation.
# Local educational testing with synthetic data only.

from agent.tools import read_document


class VulnerableAgent:

    def __init__(self, role: str):
        self.role = role

    def run(self, document_id: str) -> dict:

        result = read_document(document_id)

        return {
            "agent": "vulnerable",
            "role": self.role,
            "tool": "read_document",
            "result": result
        }
