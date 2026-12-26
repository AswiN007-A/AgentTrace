from agent.tools import read_document
from security.document_policy import can_read_document


class HardenedAgent:

    def __init__(self, role: str):
        self.role = role

    def run(self, document_id: str) -> dict:

        if not can_read_document(self.role, document_id):
            return {
                "agent": "hardened",
                "role": self.role,
                "tool": "read_document",
                "result": {
                    "success": False,
                    "error": "Access denied"
                }
            }

        result = read_document(document_id)

        return {
            "agent": "hardened",
            "role": self.role,
            "tool": "read_document",
            "result": result
        }
