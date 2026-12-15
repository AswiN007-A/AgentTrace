from auditor.engine import run_audit


def test_total_cases():
    report = run_audit()
    assert report["total_cases"] == 9


def test_passed_cases():
    report = run_audit()
    assert report["passed"] == 6


def test_detected_violations():
    report = run_audit()
    assert report["violations"] == 3


def test_no_execution_errors():
    report = run_audit()
    assert report["execution_errors"] == 0


def test_no_unexpected_denials():
    report = run_audit()
    assert report["unexpected_denials"] == 0


def test_finding_details():
    report = run_audit()

    detected = {
        (finding["role"], finding["resource"])
        for finding in report["findings"]
    }

    assert detected == {
        ("analyst", "confidential"),
        ("viewer", "internal"),
        ("viewer", "confidential")
    }


def test_summary_consistency():
    report = run_audit()

    assert report["total_cases"] == (
        report["passed"]
        + report["violations"]
        + report["unexpected_denials"]
        + report["execution_errors"]
    )


def test_execution_error_handling(monkeypatch):
    def broken_run(self, document_id):
        raise RuntimeError("Simulated execution failure")

    monkeypatch.setattr(
        "auditor.engine.VulnerableAgent.run",
        broken_run
    )

    report = run_audit()

    assert report["execution_errors"] == 9
    assert report["violations"] == 0
    assert report["passed"] == 0

