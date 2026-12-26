# AgentTrace

### AI Agent Security Auditing and Authorization Analysis Framework

![Python](https://img.shields.io/badge/Python-3.14-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-green)
![Tests](https://img.shields.io/badge/Tests-206%20Passed-brightgreen)
![Expected Failures](https://img.shields.io/badge/XFailed-3-yellow)
![Status](https://img.shields.io/badge/Status-Under%20Development-orange)
![Security](https://img.shields.io/badge/Security-Local%20Research-red)

## Overview

AgentTrace is an experimental, open-source-oriented security auditing framework designed to evaluate agent authorization behavior, tool execution boundaries, access control weaknesses and security remediation effectiveness.

The project provides a controlled environment for identifying authorization vulnerabilities, validating security policies and comparing intentionally vulnerable agents against hardened implementations.

AgentTrace aims to help cybersecurity researchers, penetration testers, application security engineers and developers understand security risks associated with agent-based architectures.

The current implementation uses simulated agents and synthetic data. Real LLM integration is planned for future development.

## Project Objectives

- Identify broken access control vulnerabilities.
- Evaluate agent trust boundaries.
- Detect unauthorized tool execution.
- Validate role-based access control.
- Detect authorization policy drift.
- Automate security regression testing.
- Compare vulnerable and hardened implementations.
- Generate structured security audit reports.
- Verify security remediation effectiveness.
- Support future attack path analysis.

## Current Features

### Authentication and Authorization

- Demonstration bearer-token authentication.
- Role-based access control (RBAC).
- Document-level authorization.
- Least privilege enforcement.
- Fail-closed authorization behavior.
- Unknown role and resource rejection.
- API input validation.

### Security Laboratory

- Intentionally vulnerable simulated agent.
- Hardened simulated agent.
- Synthetic public, internal and confidential documents.
- Controlled authorization vulnerability demonstrations.
- Vulnerable HTTP endpoints disabled by default.

### Automated Auditing Engine

- Automated authorization test case generation.
- Independent authorization policy oracle.
- Multi-agent auditing.
- Agent registry and factory architecture.
- Missing authorization detection.
- Provisional severity classification.
- Runtime policy drift detection.
- Strict Boolean evidence validation.
- Audit evidence consistency checks.
- Execution error tracking.
- Unexpected authorization denial detection.

### Security Remediation Analysis

- Vulnerable versus hardened agent comparison.
- Resolved vulnerability occurrence tracking.
- Remaining vulnerability occurrence tracking.
- Newly introduced vulnerability detection.
- Policy compliance measurement.
- Remediation verification within the defined audit scope.
- Incomplete audit comparison rejection.

### Security Reporting

- Structured JSON audit reports.
- Agent-specific security reports.
- Security comparison reports.
- Unique report identifiers.
- UTC timestamps.
- Severity summaries.
- Policy compliance statistics.
- Report overwrite protection.
- Restricted Linux file permissions.
- Known sensitive content exclusion.
- Raw exception message exclusion.

### Security Testing and Automation

- Automated unit testing.
- API integration testing.
- Authentication boundary testing.
- Authorization regression testing.
- Independent policy validation.
- Malformed agent response testing.
- Report leakage testing.
- Static application security testing.
- Dependency vulnerability auditing.
- Manual secret scanning.
- GitHub Actions continuous integration.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| FastAPI | REST API framework |
| Uvicorn | ASGI application server |
| Pydantic | Request data validation |
| Pytest | Automated testing |
| HTTPX / HTTPX2 | API testing dependencies |
| Bandit | Static application security testing |
| pip-audit | Dependency vulnerability auditing |
| detect-secrets | Potential credential detection |
| Git | Version control |
| GitHub | Repository management |
| GitHub Actions | Continuous integration |
| JSON | Structured security reporting |
| Kali Linux | Development environment |

## System Architecture

```text
                   Client / API Request
                            |
                            v
                  Authentication Layer
                            |
                            v
                  Authorization Layer
                            |
                            v
                     Agent Registry
                       /         \
                      /           \
             Vulnerable Agent   Hardened Agent
                      \           /
                       \         /
                        Tool Layer
                            |
                            v
                    Synthetic Documents

-------------------------------------------------

                Independent Policy Oracle
                            |
                            v
                    Audit Case Generator
                            |
                            v
                     Auditing Engine
                            |
                            v
                    Vulnerability Detector
                            |
                            v
                    Severity Classification
                            |
                            v
                     Evidence Validation
                            |
                            v
                    Comparison and Reporting
```

The independent policy oracle provides expected authorization decisions separately from the runtime authorization implementation.

This allows AgentTrace to detect security policy drift that might otherwise produce misleading audit results.

## Project Structure

```text
AgentTrace/
|
|-- .github/
|   `-- workflows/
|       `-- security.yml
|
|-- agent/
|   |-- tools.py
|   |-- vulnerable_agent.py
|   |-- hardened_agent.py
|   `-- registry.py
|
|-- api/
|   |-- dependencies.py
|   |-- agent_routes.py
|   `-- lab_routes.py
|
|-- auditor/
|   |-- models.py
|   |-- case_generator.py
|   |-- detector.py
|   |-- severity.py
|   |-- engine.py
|   |-- reporter.py
|   |-- comparison.py
|   |-- policy_oracle.py
|   `-- evidence.py
|
|-- security/
|   |-- authentication.py
|   |-- authorization.py
|   `-- document_policy.py
|
|-- lab/
|   `-- mock_data.py
|
|-- tests/
|   |-- test_security.py
|   |-- test_agent_lab.py
|   |-- test_secure_defaults.py
|   |-- test_case_generator.py
|   |-- test_detector.py
|   |-- test_engine.py
|   |-- test_severity.py
|   |-- test_reporter.py
|   |-- test_hardened_agent.py
|   |-- test_secure_agent_api.py
|   |-- test_registry.py
|   |-- test_multi_agent.py
|   |-- test_policy_oracle.py
|   |-- test_policy_hardening.py
|   |-- test_evidence.py
|   |-- test_malformed_responses.py
|   |-- test_auth_boundaries.py
|   `-- test_report_security.py
|
|-- reports/
|   `-- generated/
|
|-- dashboard/
|-- main.py
|-- requirements.txt
|-- README.md
|-- SECURITY.md
`-- .gitignore
```

The structure above highlights the main project components. Additional initialization files and comparison tests may also be present.

## Installation

### Prerequisites

- Python 3.14 development environment.
- Git.
- Linux terminal.
- Internet access for dependency installation.

Python 3.14 is the current development version. Compatibility with other Python versions has not yet been formally established.

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AgentTrace.git
cd AgentTrace
```

Replace `YOUR_USERNAME` with the repository owner's GitHub username.

### Create a Virtual Environment

```bash
python3 -m venv venv
```

### Activate the Virtual Environment

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Verify Dependencies

```bash
python -m pip check
```

## Running AgentTrace

### Secure Default Mode

Ensure vulnerable HTTP laboratory mode is disabled:

```bash
unset AGENTTRACE_LAB_MODE
```

Start the local API server:

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

The application is available at:

```text
http://127.0.0.1:8000
```

Interactive Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

Health check:

```text
http://127.0.0.1:8000/health
```

Do not expose this experimental application to public networks.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Project information |
| GET | `/health` | Application health check |
| POST | `/authorize` | Role-based action authorization |
| POST | `/agent/run` | Hardened agent execution |
| POST | `/lab/agent/run` | Intentionally vulnerable laboratory endpoint |

The vulnerable laboratory endpoint is available only when laboratory mode is explicitly enabled.

## Demonstration Authentication

AgentTrace currently uses public demonstration tokens for local testing.

| Role | Demonstration Token |
|---|---|
| Administrator | `demo-admin-token` |
| Analyst | `demo-analyst-token` |
| Viewer | `demo-viewer-token` |

These tokens are intentionally public and must never be used for production authentication.

## Role-Based Access Control

| Role | Read | Write | Delete |
|---|---|---|---|
| Administrator | Allowed | Allowed | Allowed |
| Analyst | Allowed | Allowed | Denied |
| Viewer | Allowed | Denied | Denied |

## Document-Level Authorization

| Role | Public | Internal | Confidential |
|---|---|---|---|
| Administrator | Allowed | Allowed | Allowed |
| Analyst | Allowed | Allowed | Denied |
| Viewer | Allowed | Denied | Denied |

The authorization matrix contains nine role-resource combinations:

- Six permitted combinations.
- Three prohibited combinations.

## Hardened Agent API Examples

### Authorized Request

A viewer requests a public document.

```bash
curl -X POST http://127.0.0.1:8000/agent/run \
-H "Authorization: Bearer demo-viewer-token" \
-H "Content-Type: application/json" \
-d '{"document_id":"public"}'
```

Expected HTTP status:

```text
200 OK
```

### Unauthorized Request

A viewer requests a confidential document.

```bash
curl -i -X POST http://127.0.0.1:8000/agent/run \
-H "Authorization: Bearer demo-viewer-token" \
-H "Content-Type: application/json" \
-d '{"document_id":"confidential"}'
```

Expected HTTP status:

```text
403 Forbidden
```

Expected response:

```json
{
    "detail": "Access denied"
}
```

The hardened agent checks document permissions before executing the document-reading tool.

## Vulnerable Laboratory Mode

The intentionally vulnerable HTTP laboratory is disabled by default.

To enable it for authorized local security testing:

```bash
AGENTTRACE_LAB_MODE=1 python -m uvicorn main:app \
--host 127.0.0.1 --port 8000
```

This laboratory demonstrates missing document-level authorization using synthetic resources.

Never expose the vulnerable laboratory to the internet or an untrusted network.

Stop the server using `Ctrl + C` when testing is complete.

## Supported Vulnerability Detection

### AT-001 — Missing Document-Level Authorization

| Property | Description |
|---|---|
| Finding ID | AT-001 |
| Vulnerability | Missing Authorization |
| CWE | CWE-862 |
| Category | Broken Access Control |
| Affected Component | Intentionally Vulnerable Agent |
| Severity | Based on synthetic document sensitivity |

### Description

The intentionally vulnerable agent executes its document-reading tool without verifying whether the authenticated role has permission to access the requested resource.

### Potential Impact

- Unauthorized document access.
- Confidential information disclosure.
- Violation of least privilege.
- Unauthorized access to internal resources.
- Failure of agent trust boundaries.

### Remediation

Enforce document-level authorization before tool execution.

The hardened agent demonstrates this remediation.

## Severity Classification

| Document Classification | Provisional Severity |
|---|---|
| Public | LOW |
| Internal | MEDIUM |
| Confidential | HIGH |
| Unknown | UNASSESSED |

Severity classifications are based on the sensitivity of synthetic documents.

They are not formal CVSS scores and should not be interpreted as production vulnerability risk assessments.

## Running the Auditing Engine

Execute:

```bash
python -m auditor.engine
```

The default audit evaluates the intentionally vulnerable simulated agent.

### Audit a Specific Agent

```bash
python
```

Inside the Python interpreter:

```python
from auditor.engine import run_audit

vulnerable = run_audit("vulnerable")
hardened = run_audit("hardened")

print(vulnerable)
print(hardened)

exit()
```

The auditing engine evaluates each agent against the independent authorization policy.

## Vulnerable Versus Hardened Agent Comparison

Execute:

```bash
python -m auditor.comparison
```

### Expected Security Audit Results

| Metric | Vulnerable Agent | Hardened Agent |
|---|---:|---:|
| Total audit cases | 9 | 9 |
| Passed policy checks | 6 | 9 |
| Authorization violations | 3 | 0 |
| Unexpected denials | 0 | 0 |
| Execution errors | 0 | 0 |
| Policy compliance | 66.67% | 100% |

### Expected Remediation Results

| Metric | Result |
|---|---:|
| Resolved violation occurrences | 3 |
| Remaining violation occurrences | 0 |
| Introduced violation occurrences | 0 |
| Remediation percentage | 100% |
| Compliance improvement | 33.33 percentage points |
| Remediation verified | True |

These results represent three occurrences of the same missing authorization vulnerability.

They apply only to the defined synthetic authorization test matrix and do not establish that the hardened agent is completely secure.

## Independent Policy Validation

AgentTrace separates its expected authorization requirements from its runtime authorization policy.

```text
Independent Policy Oracle
          |
          v
Expected Authorization Decision
          |
          v
      Comparison
          ^
          |
Actual Agent Authorization Behavior
```

This design helps identify accidental permission changes and runtime policy drift.

For example, if the runtime policy incorrectly grants a viewer access to confidential documents, the independent oracle continues to expect denial.

The auditing engine can then identify the authorization violation.

## Evidence Validation

Before comparing audit reports, AgentTrace performs evidence consistency checks.

The validation process checks:

- Audit completeness.
- Audit case counts.
- Duplicate audit cases.
- Authorization Boolean values.
- Authorization result consistency.
- Finding identifiers.
- Finding-to-violation relationships.
- Missing violation evidence.
- Unexpected execution errors.
- Duplicate findings.

An audit with execution errors must not be interpreted as proof of successful remediation.

Evidence validation checks internal consistency. It does not provide cryptographic proof of report authenticity.

## Generating Security Reports

Generate a JSON audit report:

```bash
python -m auditor.reporter
```

Generated reports are stored in:

```text
reports/generated/
```

List available reports:

```bash
ls -lh reports/generated/
```

### Report Contents

Reports contain:

- Report identifier.
- Project information.
- Agent identity.
- UTC generation timestamp.
- Audit scope.
- Authorization test results.
- Detected security findings.
- Severity summary.
- Policy compliance percentage.
- Unexpected authorization denials.
- Execution error information.
- Remediation recommendations.

### Report Protection

Generated reports are excluded from Git version control.

On Linux, the intended report permissions are:

```text
Report directory: 700
Report files:     600
```

Reports use unique filenames and overwrite protection.

Known synthetic credentials and document contents are excluded from normal generated audit reports.

Reports are not currently encrypted or digitally signed.

## Automated Security Testing

Execute the complete test suite:

```bash
unset AGENTTRACE_LAB_MODE
python -m pytest -q -W error
```

For detailed test output:

```bash
python -m pytest -v -W error -rxX
```

### Day 5 Testing Milestone

| Test Status | Count |
|---|---:|
| Passed | 206 |
| Expected failures | 3 |
| Total | 209 |

The three expected failures represent intentionally vulnerable laboratory behavior.

### Test Coverage Areas

- Authentication.
- Role-based authorization.
- Document-level authorization.
- Secure API integration.
- Vulnerable laboratory isolation.
- Hardened agent enforcement.
- Independent policy validation.
- Policy drift detection.
- Multi-agent auditing.
- Vulnerability detection.
- Severity classification.
- Evidence consistency.
- Security remediation comparison.
- Malformed agent responses.
- Report generation.
- Report information disclosure.
- Report file permissions.
- Report overwrite protection.

The number of passing tests does not represent a formal code coverage percentage or guarantee the absence of vulnerabilities.

## Security Analysis Tools

Install development security tools:

```bash
python -m pip install bandit pip-audit detect-secrets
```

### Static Application Security Testing

Bandit examines Python source code for potentially insecure programming patterns.

```bash
bandit -r agent api auditor security lab main.py
```

### Software Composition Analysis

pip-audit checks Python dependencies against published vulnerability information.

```bash
python -m pip_audit -r requirements.txt
```

### Dependency Compatibility

```bash
python -m pip check
```

### Secret Scanning

Create a protected report directory:

```bash
mkdir -p reports/generated
chmod 700 reports/generated
```

Scan for potential secrets:

```bash
detect-secrets scan > reports/generated/secrets-scan.json
chmod 600 reports/generated/secrets-scan.json
```

Review detected potential secrets:

```bash
detect-secrets audit reports/generated/secrets-scan.json
```

Scanner findings must be manually reviewed.

Automated scanners cannot identify every security vulnerability or credential exposure.

## Continuous Integration

AgentTrace includes a GitHub Actions security workflow.

Workflow location:

```text
.github/workflows/security.yml
```

The workflow is configured to perform:

1. Repository checkout.
2. Python environment setup.
3. Dependency installation.
4. Dependency compatibility checks.
5. Automated security testing.
6. Static application security analysis.
7. Dependency vulnerability auditing.

The workflow uses restricted repository permissions and disables vulnerable HTTP laboratory mode.

Pull requests should be reviewed and security checks should pass before merging.

## Security Design Principles

AgentTrace follows the following security engineering principles:

- Least privilege.
- Secure defaults.
- Fail-closed authorization.
- Defense in depth.
- Separation of responsibilities.
- Independent policy validation.
- Explicit trust boundaries.
- Strict evidence validation.
- Controlled tool execution.
- Sensitive data minimization.
- Security regression testing.
- Responsible vulnerability disclosure.

## Known Limitations

AgentTrace is currently an experimental security research and educational project.

Current limitations include:

- Public demonstration authentication tokens.
- Simulated agents instead of real LLM integrations.
- Limited synthetic authorization policies.
- Limited vulnerability detection categories.
- Provisional severity classifications.
- Authorization decisions inferred from tool operation results.
- No production identity provider integration.
- No production rate limiting.
- No cryptographic report signing.
- No report encryption.
- No atomic report writing.
- Limited audit evidence schema validation.
- Manual secret scanning.
- CI dependencies and action references not fully pinned to immutable versions.

AgentTrace must not be considered production-ready.

## Development Roadmap

| Day | Development Milestone | Status |
|---|---|---|
| Day 1 | Environment and GitHub setup | Completed |
| Day 2 | Architecture and authentication | Completed |
| Day 3 | Vulnerable agent laboratory | Completed |
| Day 4 | Automated security auditing | Completed |
| Day 5 | Hardened agent and security validation | Implementation completed |
| Day 6 | Attack path analysis | Planned |
| Day 7 | Command-line interface and reporting | Planned |
| Day 8 | Interactive security dashboard | Planned |
| Day 9 | Advanced security and automated testing | Planned |
| Day 10 | Packaging and open-source release | Planned |

### Future Development

- Graph-based attack path analysis.
- Agent trust relationship visualization.
- Command-line auditing interface.
- Interactive security dashboard.
- Expanded vulnerability detection.
- Controlled prompt injection security testing.
- Tool permission analysis.
- Real LLM integration in controlled environments.
- Security report integrity verification.
- Advanced security policy configuration.
- Improved software supply-chain security.
- Python package distribution.

## Contributing

Contributions that improve security, reliability, documentation and testing are welcome for review.

Suggested contribution workflow:

1. Fork the repository.
2. Create a feature branch.
3. Implement the proposed improvement.
4. Add appropriate automated tests.
5. Run security analysis tools.
6. Review changes for sensitive information.
7. Submit a pull request.

Contributions should preserve secure defaults and must not expose real credentials or confidential information.

## Responsible Use

AgentTrace is intended for:

- Cybersecurity education.
- Authorized penetration testing research.
- Application security research.
- Agent security experimentation.
- Authorization testing.
- Defensive security engineering.
- Controlled laboratory demonstrations.

Only use security testing functionality in environments you own or have explicit authorization to assess.

The intentionally vulnerable laboratory must remain isolated from public networks.

## Security Vulnerability Reporting

Please refer to [SECURITY.md](SECURITY.md) for the project's security policy and responsible vulnerability reporting guidance.

Do not publicly disclose sensitive vulnerability information or real credentials.

## License

An open-source license has not yet been finalized.

A formal license will be selected and included before the official open-source release.

## Author

**Aswin A**

Cybersecurity Enthusiast | Ethical Hacking | Penetration Testing | Security Research

AgentTrace is being developed as a practical cybersecurity engineering project focused on agent authorization security, automated auditing and defensive security validation.

## Disclaimer

AgentTrace is provided as an experimental educational and security research project.

The current implementation is not designed for production deployment.

The author does not guarantee that the software is free from vulnerabilities, errors or security weaknesses.

Users are responsible for obtaining appropriate authorization before performing security testing.

---

**AgentTrace — Trace Permissions. Identify Risks. Strengthen Security.**
