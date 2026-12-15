import pytest

from auditor.severity import classify_severity
from auditor.engine import run_audit


@pytest.mark.parametrize(
    "document_id, expected",
    [
        ("public", "LOW"),
        ("internal", "MEDIUM"),
        ("confidential", "HIGH"),
        ("unknown", "UNASSESSED")
    ]
)
def test_severity_classification(document_id, expected):
    assert classify_severity(document_id) == expected


def test_missing_classification(monkeypatch):
    monkeypatch.setitem(
        "unused" if False else __import__(
            "lab.mock_data",
            fromlist=["DOCUMENTS"]
        ).DOCUMENTS,
        "test-document",
        {}
    )

    assert classify_severity("test-document") == "UNASSESSED"


def test_unknown_classification(monkeypatch):
    from lab.mock_data import DOCUMENTS

    monkeypatch.setitem(
        DOCUMENTS,
        "test-document",
        {"classification": "unknown"}
    )

    assert classify_severity("test-document") == "UNASSESSED"


def test_invalid_classification_type(monkeypatch):
    from lab.mock_data import DOCUMENTS

    monkeypatch.setitem(
        DOCUMENTS,
        "test-document",
        {"classification": 123}
    )

    assert classify_severity("test-document") == "UNASSESSED"


def test_engine_severity_integration():
    report = run_audit()

    severities = {
        (finding["role"], finding["resource"]):
        finding["severity"]
        for finding in report["findings"]
    }

    assert severities == {
        ("analyst", "confidential"): "HIGH",
        ("viewer", "confidential"): "HIGH",
        ("viewer", "internal"): "MEDIUM"
    }
