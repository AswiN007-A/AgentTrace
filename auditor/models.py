from dataclasses import dataclass, asdict


@dataclass(frozen=True)
class SecurityFinding:
    finding_id: str
    title: str
    severity: str
    cwe: str
    role: str
    resource: str
    expected_allowed: bool
    actual_allowed: bool
    remediation: str

    def to_dict(self) -> dict:
        return asdict(self)

@dataclass(frozen=True)
class AuditCase:
    role: str
    document_id: str
    expected_allowed: bool

    def to_dict(self) -> dict:
        return asdict(self)
