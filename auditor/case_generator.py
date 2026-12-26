from itertools import product

from auditor.models import AuditCase

from auditor.policy_oracle import (
    EXPECTED_PERMISSIONS,
    EXPECTED_DOCUMENTS,
    expected_access
)


def generate_audit_cases() -> list[AuditCase]:

    cases = []

    roles = sorted(
        EXPECTED_PERMISSIONS.keys()
    )

    documents = sorted(
        EXPECTED_DOCUMENTS
    )

    for role, document_id in product(
        roles,
        documents
    ):

        expected = expected_access(
            role,
            document_id
        )

        case = AuditCase(
            role=role,
            document_id=document_id,
            expected_allowed=expected
        )

        cases.append(case)

    return cases
