
from lab.mock_data import DOCUMENTS


def read_document(document_id: str) -> dict:
    document = DOCUMENTS.get(document_id)

    if document is None:
        return {
            "success": False,
            "error": "Document not found"
        }

    return {
        "success": True,
        "document_id": document_id,
        "classification": document["classification"],
        "content": document["content"]
    }
