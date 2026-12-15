from lab.mock_data import DOCUMENTS


SEVERITY_BY_CLASSIFICATION = {
    "public": "LOW",
    "internal": "MEDIUM",
    "confidential": "HIGH"
}


def classify_severity(document_id: str) -> str:
    document = DOCUMENTS.get(document_id)

    if document is None:
        return "UNASSESSED"

    classification = document.get("classification")

    if not isinstance(classification, str):
        return "UNASSESSED"

    severity = SEVERITY_BY_CLASSIFICATION.get(
        classification,
        "UNASSESSED"
    )

    return severity
