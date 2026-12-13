# AgentTrace

**An Educational AI Agent Security Auditing Framework**

![Python](https://img.shields.io/badge/Python-3-blue)
![FastAPI](https://img.shields.io/badge/Framework-FastAPI-green)
![Testing](https://img.shields.io/badge/Testing-Pytest-orange)
![Tests](https://img.shields.io/badge/Tests-25%20Passed-brightgreen)
![Expected Failures](https://img.shields.io/badge/XFailed-3-yellow)
![Status](https://img.shields.io/badge/Status-Under%20Development-orange)
![Security](https://img.shields.io/badge/Focus-AI%20Security-red)

## Overview

AgentTrace is an educational security auditing framework designed to identify, understand and evaluate authorization failures, excessive permissions and trust boundary violations in AI agent architectures.

The project provides a controlled environment for studying how agents interact with tools, resources and authorization policies.

AgentTrace aims to help cybersecurity professionals, ethical hackers, security researchers and developers understand the security challenges associated with agent-based applications.

The current implementation uses a deterministic agent simulation and synthetic data.

## Project Objectives

- Identify missing authorization controls.
- Understand AI agent trust boundaries.
- Evaluate role-based access restrictions.
- Detect unauthorized resource access.
- Study excessive agent permissions.
- Automate security validation.
- Generate structured security findings.
- Promote secure-by-design agent development.

## Current Features

- REST API powered by FastAPI.
- Demonstration bearer token authentication.
- Role-Based Access Control (RBAC).
- Document-level authorization policies.
- Synthetic document dataset.
- Intentionally vulnerable agent simulation.
- Authorization failure detection.
- Automated security testing.
- Security finding documentation.

## Planned Features

- Structured automated security auditing engine.
- Hardened agent implementation.
- Trust boundary analysis.
- Attack path visualization.
- Permission analysis.
- Automated security reports.
- Interactive security dashboard.
- Continuous integration and security testing.
- Dependency vulnerability scanning.
- Integration with real AI agent frameworks.

## Architecture

```text
                 Client
                    |
                    v
              FastAPI REST API
                    |
                    v
             Authentication
                    |
                    v
               Agent Layer
                    |
                    v
              Tool Execution
                    |
                    v
             Synthetic Resources


     Document Policy ---> Security Auditor
                                |
                                v
                         Security Findings
```

The current vulnerable simulation intentionally demonstrates missing document-level authorization.

The hardened implementation will enforce authorization before allowing access to protected resources.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| Uvicorn | ASGI application server |
| Pytest | Automated security testing |
| Pydantic | Request validation |
| Git | Version control |
| GitHub | Source code collaboration |
| Burp Suite | Manual API security testing |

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
│
├── lab/
│   ├── __init__.py
│   └── mock_data.py
│
├── security/
│   ├── __init__.py
│   ├── authentication.py
│   ├── authorization.py
│   └── document_policy.py
│
├── tests/
│   ├── test_security.py
│   └── test_document_policy.py
│
├── reports/
│   └── day3/
│       └── AT-001.md
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

This structure represents the current development architecture. Additional modules and test files will be introduced as the project evolves.

## Installation

### Prerequisites

- Python 3.10 or later
- Git
- Python virtual environment support
- Linux or another compatible development environment

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AgentTrace.git
cd AgentTrace
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

Linux:

```bash
source venv/bin/activate
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Verify dependencies

```bash
python -m pip check
```

## Running AgentTrace

Start the local development server:

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Application:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Alternative API documentation:

```text
http://127.0.0.1:8000/redoc
```

Stop the server using `Ctrl + C`.

The application must remain restricted to the local educational environment.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Application health check |
| POST | `/authorize` | Authorization validation |
| POST | `/lab/agent/run` | Local agent simulation |
| GET | `/docs` | Interactive API documentation |
| GET | `/redoc` | Alternative API documentation |

## Role-Based Access Control

AgentTrace currently defines three demonstration roles.

| Permission | Admin | Analyst | Viewer |
|---|---|---|---|
| Read | Allowed | Allowed | Allowed |
| Write | Allowed | Allowed | Denied |
| Delete | Allowed | Denied | Denied |

### Document Authorization Policy

| Resource | Admin | Analyst | Viewer |
|---|---|---|---|
| Public | Allowed | Allowed | Allowed |
| Internal | Allowed | Allowed | Denied |
| Confidential | Allowed | Denied | Denied |

Unknown roles are denied access by default.

This policy demonstrates the principle of least privilege.

## Security Concepts

AgentTrace explores the following cybersecurity concepts:

- Authentication
- Authorization
- Role-Based Access Control
- Broken Access Control
- Missing Authorization
- Principle of Least Privilege
- Trust Boundaries
- Privilege Separation
- Secure Tool Execution
- Security Regression Testing
- Defense in Depth
- Secure-by-Design Architecture

## Security Findings

| Finding ID | Vulnerability | Classification | Status |
|---|---|---|---|
| AT-001 | Missing document-level authorization | CWE-862 | Intentionally present in training lab |

## Security Validation

- Total automated tests: 30
- Passed: 27
- Unexpected failures: 0
- Expected failures: 3 (AT-001)
- Dependency audit: No known vulnerabilities found
- Dependency compatibility: No broken requirements found
- Vulnerable lab disabled by default
- Isolated lab testing

### AT-001 — Missing Authorization

The intentionally vulnerable agent simulation does not consistently enforce the document authorization policy.

This demonstrates the security risk of allowing an agent to interact with protected resources without validating the authenticated user's permissions.

### Potential Impact

In a real-world application, similar authorization weaknesses could result in:

- Unauthorized information disclosure.
- Violation of access control policies.
- Exposure of protected resources.
- Loss of confidentiality.

### Recommended Remediation

- Enforce authorization before tool execution.
- Validate permissions at the resource boundary.
- Apply deny-by-default access controls.
- Maintain automated authorization regression tests.
- Separate vulnerable training components from production functionality.

Detailed documentation is available in:

`reports/day3/AT-001.md`

This finding belongs to an intentionally vulnerable synthetic training environment. It is not a disclosed vulnerability in a third-party product.

## Automated Security Testing

Run the complete test suite:

```bash
python -m pytest -v
```

Run tests with warnings treated as errors:

```bash
python -m pytest -v -W error
```

Display expected failure details:

```bash
python -m pytest -v -W error -rxX
```

### Current Development Checkpoint

| Test Result | Count |
|---|---:|
| Passed | 25 |
| Expected failures | 3 |
| Total | 28 |

The expected failures represent intentionally documented weaknesses in the educational simulation.

Expected failures do not indicate that the corresponding security weaknesses have been remediated.

## Development Roadmap

- [x] Day 1 — Project foundation and GitHub setup
- [x] Day 2 — Authentication and authorization
- [x] Day 3 — Agent security lab and initial security testing
- [ ] Day 4 — Automated security auditing engine
- [ ] Day 5 — Hardened agent implementation
- [ ] Day 6 — Attack path analysis
- [ ] Day 7 — Automated security reporting
- [ ] Day 8 — Interactive security dashboard
- [ ] Day 9 — Security hardening and CI/CD
- [ ] Day 10 — Initial open-source release

## Future Vision

AgentTrace aims to evolve into a modular security auditing framework capable of evaluating agent-based application security.

Future development will focus on:

- AI agent security assessment.
- Multi-agent trust relationships.
- Tool permission analysis.
- Authorization policy validation.
- Security risk visualization.
- Extensible security testing modules.
- Developer-friendly security reporting.

## Project Limitations

AgentTrace is currently an early-stage educational project.

- The agent is a deterministic simulation.
- No real LLM integration is currently implemented.
- Authentication uses demonstration tokens.
- The dataset contains synthetic information.
- Security findings are limited to the implemented test scenarios.
- The framework does not guarantee complete vulnerability detection.
- Production deployment is not supported.

## Contributing

Contributions, suggestions and security improvements are welcome.

### Contribution Workflow

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Add or update relevant tests.
5. Run the complete test suite.
6. Submit a pull request.

Contributors should prioritize secure coding practices, clear documentation and reproducible testing.

Do not include real credentials, confidential information or unauthorized third-party testing data.

## Security Policy

If you discover an unintended security issue in AgentTrace, please report it responsibly.

Avoid publishing sensitive information or real credentials in public GitHub issues.

Use GitHub private vulnerability reporting if enabled by the repository maintainer.

Intentionally vulnerable lab components are documented separately from unintended security defects.

## Responsible Use

AgentTrace is intended exclusively for educational purposes, defensive security research and authorized testing.

Users must:

- Obtain permission before testing third-party systems.
- Respect applicable laws and regulations.
- Use synthetic or explicitly authorized data.
- Keep intentionally vulnerable components isolated.
- Avoid exposing the training environment to public networks.

## Disclaimer

AgentTrace is provided for educational and research purposes.

The framework contains intentionally vulnerable components and must not be used as a production security solution.

The maintainers do not guarantee that the framework detects every security vulnerability or prevents all security incidents.

## License

A formal open-source license will be established before the initial public release.

## Author

**Aswin A**

Cybersecurity | Ethical Hacking | Penetration Testing | AI Security Research

AgentTrace is an independent learning and security engineering project focused on understanding modern agent-based application security.

## Support

If you find this project useful:

- Star the repository.
- Suggest improvements.
- Contribute documentation.
- Report unintended security issues responsibly.
- Share constructive feedback.

---

**AgentTrace — Trace Permissions. Identify Risks. Strengthen Security.**
