# AgentTrace

### AI Agent Security Auditing Framework

**Trace Permissions. Identify Risks. Strengthen Security.**

![Status](https://img.shields.io/badge/Status-Active_Development-blue)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![FastAPI](https://img.shields.io/badge/Framework-FastAPI-009688)
![Platform](https://img.shields.io/badge/Platform-Linux-orange)
![Security](https://img.shields.io/badge/Focus-AI_Security-red)
![Tests](https://img.shields.io/badge/Tests-62_Passed-green)

---

## Overview

AgentTrace is an open-source security auditing framework under development, designed to identify authorization weaknesses, access control violations and insecure tool execution within simulated AI agent environments.

The project combines security testing, role-based access control, automated auditing, vulnerability classification and structured security reporting.

AgentTrace currently operates within a controlled local environment using synthetic documents and demonstration authentication tokens.

The long-term objective is to develop a modular framework for AI agent security assessment, red teaming and defensive security validation.

---

## Project Objectives

- Identify authorization weaknesses in AI agent workflows.
- Evaluate role-based access control enforcement.
- Detect unauthorized access to restricted resources.
- Automate security test case generation.
- Compare expected and actual authorization behavior.
- Classify detected security findings.
- Generate structured security reports.
- Validate security remediation through regression testing.
- Develop terminal-based security auditing capabilities.
- Provide an extensible foundation for AI security research.

---

## Current Features

### Authentication and Access Control

- Bearer token authentication.
- Role-based access control (RBAC).
- Document-level authorization policies.
- Authentication and authorization error handling.
- Default-deny permission checks.

### Security Testing Laboratory

- Intentionally vulnerable agent simulation.
- Synthetic public, internal and confidential documents.
- Controlled authorization testing.
- Vulnerable API disabled by default.
- Local testing without external AI services.

### Automated Auditing Engine

- Deterministic security test case generation.
- Automated role-resource combinations.
- Expected versus actual authorization comparison.
- Unauthorized access detection.
- Unexpected access denial detection.
- Malformed response validation.
- Execution error isolation.
- Structured security findings.

### Severity Classification

- Document sensitivity-based severity classification.
- High, medium and low severity labels.
- Unassessed classification for unknown metadata.
- CWE-based vulnerability identification.

### Security Reporting

- Automated JSON report generation.
- Unique report identifiers.
- UTC timestamps.
- Report schema versioning.
- Severity distribution summaries.
- Policy compliance calculations.
- Detailed findings and remediation recommendations.
- Exclusive file creation to prevent overwriting.
- Generated report exclusion from Git.

### Automated Testing

- Authentication regression tests.
- Authorization policy tests.
- Vulnerability detection tests.
- Secure-default validation.
- Audit case generation tests.
- Auditing engine tests.
- Severity classification tests.
- JSON reporting tests.

---

## System Architecture

```mermaid
flowchart TD
    A[Audit Case Generator] --> B[Auditing Engine]
    P[Authorization Policy] --> A
    D[Synthetic Documents] --> A
    B --> C[Vulnerable Agent]
    C --> E[Document Reading Tool]
    E --> D
    C --> F[Actual Authorization Result]
    F --> G[Vulnerability Detector]
    A --> G
    G --> H[Severity Classifier]
    H --> I[Structured Security Findings]
    I --> J[JSON Reporting Module]
    J --> K[Local Security Report]
```

AgentTrace separates authorization policies, agent behavior, vulnerability detection and reporting into independent modules.

This modular architecture is intended to support future CLI, dashboard and hardened-agent integrations.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API framework |
| Uvicorn | ASGI application server |
| Pydantic | Request data validation |
| Pytest | Automated testing |
| HTTPX / HTTPX2 | API testing dependencies |
| JSON | Structured report format |
| Git | Version control |
| GitHub | Repository and collaboration |
| pip-audit | Dependency vulnerability auditing |
| Linux | Primary development environment |

---

## Project Structure

```text
AgentTrace/
│
├── agent/
│   ├── __init__.py
│   ├── tools.py
│   └── vulnerable_agent.py
│
├── api/
│   ├── __init__.py
│   └── lab_routes.py
│
├── auditor/
│   ├── __init__.py
│   ├── models.py
│   ├── case_generator.py
│   ├── detector.py
│   ├── engine.py
│   ├── severity.py
│   └── reporter.py
│
├── security/
│   ├── __init__.py
│   ├── authentication.py
│   ├── authorization.py
│   └── document_policy.py
│
├── lab/
│   ├── __init__.py
│   └── mock_data.py
│
├── reports/
│   ├── day3/
│   └── generated/
│
├── tests/
│   ├── test_security.py
│   ├── test_agent_lab.py
│   ├── test_detector.py
│   ├── test_secure_defaults.py
│   ├── test_case_generator.py
│   ├── test_engine.py
│   ├── test_severity.py
│   └── test_reporter.py
│
├── dashboard/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

Generated reports, virtual environments and Python cache files are excluded from version control.

The dashboard directory is reserved for future development.

---

## Installation

### Prerequisites

- Python
- Git
- pip
- Linux recommended

The current development environment uses Kali Linux and Python 3.14.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AgentTrace.git
cd AgentTrace
```

Replace `YOUR_USERNAME` with the actual repository owner's GitHub username.

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Verify installation

```bash
python -m pip check
```

---

## Running AgentTrace

### Start the REST API

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

The API is available at:

```text
http://127.0.0.1:8000
```

Interactive Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

Health check:

```text
http://127.0.0.1:8000/health
```

The server is intentionally bound to localhost for controlled development and testing.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Project information |
| GET | `/health` | Application health check |
| POST | `/authorize` | Authentication and authorization validation |
| POST | `/lab/agent/run` | Intentionally vulnerable lab endpoint |

The vulnerable lab endpoint is unavailable unless lab mode is explicitly enabled.

---

## Authentication

AgentTrace currently uses demonstration bearer tokens for local testing.

| Role | Demonstration Token |
|---|---|
| Admin | `demo-admin-token` |
| Analyst | `demo-analyst-token` |
| Viewer | `demo-viewer-token` |

These tokens are public synthetic testing values.

They must never be used as production credentials.

### Authorization example

```bash
curl -X POST http://127.0.0.1:8000/authorize \
  -H "Authorization: Bearer demo-admin-token" \
  -H "Content-Type: application/json" \
  -d '{"action":"delete"}'
```

Expected response:

```json
{
    "role": "admin",
    "action": "delete",
    "authorized": true
}
```

---

## Role-Based Access Control

### Action permissions

| Role | Read | Write | Delete |
|---|---|---|---|
| Admin | Allowed | Allowed | Allowed |
| Analyst | Allowed | Allowed | Denied |
| Viewer | Allowed | Denied | Denied |

### Document access policy

| Role | Public | Internal | Confidential |
|---|---|---|---|
| Admin | Allowed | Allowed | Allowed |
| Analyst | Allowed | Allowed | Denied |
| Viewer | Allowed | Denied | Denied |

The auditing engine uses the document access policy as its expected authorization baseline.

---

## Secure Defaults

The intentionally vulnerable API is disabled by default.

To ensure lab mode is disabled:

```bash
unset AGENTTRACE_LAB_MODE
```

Start the normal application:

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

The vulnerable lab endpoint should not appear in the API documentation.

### Enable the local security laboratory

Only enable this mode for controlled local testing:

```bash
AGENTTRACE_LAB_MODE=1 python -m uvicorn main:app \
  --host 127.0.0.1 --port 8000
```

Do not expose the intentionally vulnerable laboratory to public networks.

---

## Automated Security Auditing

The auditing engine automatically generates combinations of roles and documents.

Current laboratory configuration:

- 3 user roles.
- 3 synthetic documents.
- 9 authorization test cases.

Execute the auditing engine:

```bash
python -m auditor.engine
```

The auditing engine operates directly on the simulated agent and does not require the FastAPI server to be running.

### Audit Workflow

1. Generate role-resource combinations.
2. Retrieve expected authorization permissions.
3. Execute the simulated agent.
4. Validate the returned authorization result.
5. Compare expected and actual behavior.
6. Detect authorization violations.
7. Classify provisional severity.
8. Generate structured audit results.

### Audit Outcomes

| Status | Description |
|---|---|
| PASS | Expected and actual authorization match |
| VIOLATION | Unauthorized access was granted |
| UNEXPECTED_DENIAL | Authorized access was incorrectly denied |
| Execution error | The audit could not evaluate a case |

Execution errors are recorded separately and are not treated as successful security checks.

---

## Current Audit Results

| Metric | Result |
|---|---:|
| Total audit cases | 9 |
| Passed policy checks | 6 |
| Authorization violations | 3 |
| Unexpected denials | 0 |
| Execution errors | 0 |
| Policy compliance | 66.67% |

Policy compliance measures successful checks within the current synthetic test set.

It is not an overall application security score.

---

## Vulnerability Findings

### AT-001: Unauthorized Document Access

| Attribute | Details |
|---|---|
| Finding ID | AT-001 |
| Vulnerability category | Broken Access Control |
| CWE | CWE-862 |
| Weakness | Missing Authorization |
| Affected component | Vulnerable agent |
| Status | Intentionally vulnerable |
| Environment | Synthetic local laboratory |

### Description

The vulnerable agent executes its document reading tool without enforcing the document-level authorization policy.

As a result, restricted documents can be returned to roles that should not have permission to access them.

### Detected Occurrences

| Role | Resource | Expected | Actual | Severity |
|---|---|---|---|---|
| Analyst | Confidential | Denied | Allowed | High |
| Viewer | Confidential | Denied | Allowed | High |
| Viewer | Internal | Denied | Allowed | Medium |

These three occurrences represent the same underlying authorization weakness rather than three unrelated vulnerabilities.

### Security Impact

In a real application, a similar weakness could expose restricted information to unauthorized users.

The current laboratory uses synthetic data only.

### Recommended Remediation

- Enforce document-level authorization before tool execution.
- Apply default-deny authorization policies.
- Validate the requesting user's permissions.
- Prevent restricted resources from being returned to unauthorized roles.
- Verify remediation using automated regression tests.

Reference:

https://cwe.mitre.org/data/definitions/862.html

---

## Severity Classification

AgentTrace currently uses a provisional severity classification model based on synthetic document sensitivity.

| Document Classification | Provisional Severity |
|---|---|
| Public | Low |
| Internal | Medium |
| Confidential | High |
| Unknown | Unassessed |

### Current Severity Distribution

| Severity | Count |
|---|---:|
| Critical | 0 |
| High | 2 |
| Medium | 1 |
| Low | 0 |
| Informational | 0 |
| Unassessed | 0 |

### Severity Limitations

The current classifier does not implement official CVSS scoring.

It does not comprehensively evaluate exploitability, business impact, environmental factors, integrity or availability.

Severity labels should therefore be interpreted as preliminary laboratory classifications.

---

## Automated Security Reporting

Generate a JSON security report:

```bash
python -m auditor.reporter
```

Example terminal output:

```text
[+] Report saved: reports/generated/agenttrace_<uuid>.json
```

### Report Directory

```text
reports/generated/
```

### Report Contents

Each generated report includes:

- Report schema version.
- Unique report identifier.
- Project name.
- UTC generation timestamp.
- Audit scope.
- Severity methodology.
- Total audit cases.
- Successful policy checks.
- Authorization violations.
- Unexpected denials.
- Execution errors.
- Policy compliance percentage.
- Severity distribution.
- Structured findings.
- Individual audit results.
- Remediation recommendations.

### Example JSON Report

The following is an abbreviated example:

```json
{
    "schema_version": "1.0",
    "report_id": "a5d86e47-6b39-4c84-9f12-72d84ce561b0",
    "project": "AgentTrace",
    "generated_at": "2026-12-15T10:30:00+00:00",
    "scope": "Synthetic local security lab",
    "severity_method": "Provisional document sensitivity",
    "summary": {
        "total_cases": 9,
        "passed": 6,
        "violations": 3,
        "unexpected_denials": 0,
        "execution_errors": 0,
        "policy_compliance_percent": 66.67
    },
    "severity_summary": {
        "CRITICAL": 0,
        "HIGH": 2,
        "MEDIUM": 1,
        "LOW": 0,
        "INFORMATIONAL": 0,
        "UNASSESSED": 0
    },
    "findings": [
        {
            "finding_id": "AT-001",
            "title": "Unauthorized document access",
            "severity": "HIGH",
            "cwe": "CWE-862",
            "role": "viewer",
            "resource": "confidential",
            "expected_allowed": false,
            "actual_allowed": true,
            "remediation": "Enforce document-level authorization before tool execution."
        }
    ]
}
```

The complete report contains all detected occurrences, audit results and execution errors.

### Report Security

Newly generated reports use restrictive POSIX file

permissions (0600), with exclusive file creation to

prevent accidental overwriting.

Generated reports are excluded from Git.

Report filenames use randomly generated UUIDs.

Exclusive file creation prevents accidental overwriting of existing reports.

Restrictive POSIX file permissions and overwrite regression tests are part of the current security-hardening milestone.

Reports are not currently encrypted or digitally signed.

---

## Terminal Usage

AgentTrace currently supports direct Python module execution.

| Command | Function |
|---|---|
| `python -m auditor.engine` | Execute automated security auditing |
| `python -m auditor.reporter` | Generate a JSON security report |
| `python -m pytest` | Run automated tests |
| `python -m pip check` | Check dependency compatibility |

### Planned Dedicated CLI

The following commands represent planned functionality and are not implemented yet:

```bash
agenttrace --help
agenttrace --version
agenttrace audit --lab
agenttrace cases
agenttrace policy
agenttrace report
agenttrace dashboard
```

---

## Automated Testing

AgentTrace uses Pytest to validate security controls and detect regressions.

Run the complete test suite:

```bash
unset AGENTTRACE_LAB_MODE
python -m pytest -v -W error -rxX
```

### Run Individual Test Modules

```bash
python -m pytest tests/test_security.py -v
python -m pytest tests/test_agent_lab.py -v
python -m pytest tests/test_detector.py -v
python -m pytest tests/test_secure_defaults.py -v
python -m pytest tests/test_case_generator.py -v
python -m pytest tests/test_engine.py -v
python -m pytest tests/test_severity.py -v
python -m pytest tests/test_reporter.py -v
```

### Day 4 Security Validation

| Metric | Result |
|---|---:|
| Total automated tests | 65 |
| Passed | 62 |
| Unexpected failures | 0 |
| Expected failures | 3 |
| Test execution time | 0.72 seconds |
| Known dependency vulnerabilities | None found |
| Dependency compatibility | Passed |

The three expected failures represent intentional
authorization weaknesses in the synthetic training agent.

A successful test suite and dependency audit do not
guarantee the absence of security vulnerabilities.


## Dependency Security

Install the dependency auditing tool:

```bash
python -m pip install pip-audit
```

Audit project dependencies:

```bash
python -m pip_audit -r requirements.txt
```

Check dependency compatibility:

```bash
python -m pip check
```

Dependency auditing identifies known published vulnerabilities in project dependencies.

A clean dependency audit does not guarantee that the application is free of vulnerabilities.

---

## Security Design Principles

AgentTrace follows the following development principles:

- Least privilege.
- Default-deny authorization.
- Secure defaults.
- Separation of responsibilities.
- Input and response validation.
- Controlled vulnerability simulation.
- Automated regression testing.
- Data minimization.
- Defensive report storage.
- Explicit security limitations.

---

## Current Limitations

AgentTrace is currently an educational security auditing framework under active development.

The following limitations apply:

- Uses simulated agents rather than real LLM integrations.
- Uses demonstration authentication tokens.
- Supports a limited synthetic document model.
- Focuses primarily on authorization weaknesses.
- Does not currently scan arbitrary external AI applications.
- Does not implement comprehensive CVSS scoring.
- Does not provide production-grade authentication.
- Does not encrypt or digitally sign security reports.
- Does not guarantee atomic report writes.
- Does not yet provide an installed command-line executable.
- Does not yet provide a functional graphical dashboard.

The project should not be treated as a complete production security solution.

---

## Development Roadmap

| Milestone | Description | Status |
|---|---|---|
| Day 1 | Project initialization and GitHub integration | Completed |
| Day 2 | Authentication and role-based access control | Completed |
| Day 3 | Vulnerable agent security laboratory | Completed |
| Day 4 | Automated auditing and JSON reporting | Final validation |
| Day 5 | Hardened agent implementation | Planned |
| Day 6 | Attack path analysis | Planned |
| Day 7 | Dedicated CLI and advanced reporting | Planned |
| Day 8 | Security dashboard | Planned |
| Day 9 | Security hardening and automated validation | Planned |
| Day 10 | Packaging and open-source release | Planned |

---

## Future Enhancements

- Hardened AI agent simulation.
- Vulnerable versus hardened agent comparison.
- Attack path visualization.
- Dedicated terminal interface.
- Interactive security dashboard.
- Improved report formats.
- Comprehensive severity scoring.
- Continuous integration security checks.
- Secret scanning.
- Static application security testing.
- Extensible agent adapters.
- Authorized real-world AI security testing.
- Open-source package distribution.

---

## Contributing

Contributions, security improvements and constructive feedback are welcome.

### Contribution Workflow

1. Fork the repository.
2. Create a feature branch.
3. Implement the proposed changes.
4. Add appropriate automated tests.
5. Run the complete test suite.
6. Review changes for security issues.
7. Submit a pull request.

Example:

```bash
git switch -c feature/new-improvement
```

After implementing and testing changes:

```bash
git add <changed-files>
git commit -m "Describe the improvement"
git push -u origin feature/new-improvement
```

Do not commit credentials, private keys, sensitive reports or personal information.

---

## Security and Responsible Disclosure

If you discover a vulnerability in AgentTrace itself, avoid publicly posting sensitive exploitation details before the issue can be reviewed.

Contact the repository maintainer privately through an available GitHub contact or private vulnerability reporting channel.

The intentionally vulnerable training agent and its documented authorization weakness are expected educational behavior.

Unexpected vulnerabilities in the framework should be reported separately.

---

## Ethical Use Disclaimer

AgentTrace is intended for:

- Cybersecurity education.
- Authorized security assessments.
- AI security research.
- Controlled red teaming exercises.
- Defensive security validation.
- Secure software development training.

Only perform security testing against systems that you own or have explicit authorization to assess.

The project must not be used to access systems, accounts or information without permission.

---

## License

License selection is pending.

An explicit open-source license will be added before the formal public release.

---

## Author

**Aswin A**

Cybersecurity | Ethical Hacking | Red Teaming | AI Security Research

AgentTrace is being developed as a hands-on cybersecurity engineering and security research project focused on understanding, detecting and remediating authorization weaknesses.

---

## Project Status

AgentTrace is under active development.

Current milestone: Day 4 — Automated Security Auditing and Reporting.

Next milestone: Day 5 — Hardened Agent Implementation.

---

**AgentTrace — Trace Permissions. Identify Risks. Strengthen Security.**
