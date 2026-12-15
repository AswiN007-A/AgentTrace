from itertools import product

from auditor.models import AuditCase
from security.document_policy import (
    DOCUMENT_PERMISSIONS,
    can_read_document
)
from lab.mock_data import DOCUMENTS


def generate_audit_cases() -> list[AuditCase]:
    cases = []

    roles = sorted(DOCUMENT_PERMISSIONS.keys())
    documents = sorted(DOCUMENTS.keys())

    for role, document_id in product(roles, documents):
        expected = can_read_document(role, document_id)

        case = AuditCase(
            role=role,
            document_id=document_id,
            expected_allowed=expected
        )

        cases.append(case)

    return cases
