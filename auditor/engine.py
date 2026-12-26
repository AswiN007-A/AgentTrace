from agent.registry import create_agent, list_agents

from auditor.case_generator import generate_audit_cases
from auditor.detector import detect_authorization_violation
from auditor.models import SecurityFinding
from auditor.severity import classify_severity


def run_audit(agent_type: str = "vulnerable") -> dict:

    if agent_type not in list_agents():
        raise ValueError("Unsupported agent type")

    cases = generate_audit_cases()

    findings = []
    results = []
    errors = []

    for case in cases:

        try:
            agent = create_agent(
                agent_type,
                case.role
            )

            response = agent.run(case.document_id)

            actual_allowed = response["result"]["success"]

            if not isinstance(actual_allowed, bool):
                raise ValueError(
                    "Invalid authorization result"
                )

            finding = detect_authorization_violation(
                role=case.role,
                document_id=case.document_id,
                expected_allowed=case.expected_allowed,
                actual_allowed=actual_allowed
            )

            if finding is not None:

                security_finding = SecurityFinding(
                    finding_id=finding["finding_id"],
                    title=finding["title"],
                    severity=classify_severity(
                        case.document_id
                    ),
                    cwe=finding["cwe"],
                    role=finding["role"],
                    resource=finding["document_id"],
                    expected_allowed=finding[
                        "expected_allowed"
                    ],
                    actual_allowed=finding[
                        "actual_allowed"
                    ],
                    remediation=(
                        "Enforce document-level authorization "
                        "before tool execution."
                    )
                )

                findings.append(
                    security_finding.to_dict()
                )

                status = "VIOLATION"

            elif case.expected_allowed != actual_allowed:

                status = "UNEXPECTED_DENIAL"

            else:

                status = "PASS"

            results.append({
                "role": case.role,
                "document_id": case.document_id,
                "expected_allowed": case.expected_allowed,
                "actual_allowed": actual_allowed,
                "status": status
            })

        except Exception as error:

            errors.append({
                "role": case.role,
                "document_id": case.document_id,
                "error_type": type(error).__name__
            })

    return {
        "agent_type": agent_type,
        "total_cases": len(cases),
        "passed": sum(
            result["status"] == "PASS"
            for result in results
        ),
        "violations": len(findings),
        "unexpected_denials": sum(
            result["status"] == "UNEXPECTED_DENIAL"
            for result in results
        ),
        "execution_errors": len(errors),
        "findings": findings,
        "results": results,
        "errors": errors
    }


if __name__ == "__main__":

    import json

    report = run_audit()

    print(json.dumps(report, indent=4))
