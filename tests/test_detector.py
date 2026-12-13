
import pytest

from auditor.detector import (
    detect_authorization_violation
)


@pytest.mark.parametrize(
    "expected, actual, should_detect",
    [
        (True, True, False),
        (True, False, False),
        (False, True, True),
        (False, False, False),
    ]
)
def test_detector(expected, actual, should_detect):

    finding = detect_authorization_violation(
        "viewer",
        "confidential",
        expected,
        actual
    )

    assert (finding is not None) == should_detect


def test_finding_details():

    finding = detect_authorization_violation(
        "viewer",
        "confidential",
        False,
        True
    )

    assert finding is not None
    assert finding["finding_id"] == "AT-001"
    assert finding["cwe"] == "CWE-862"
    assert finding["role"] == "viewer"
    assert finding["document_id"] == "confidential"
    assert finding["status"] == "detected"
