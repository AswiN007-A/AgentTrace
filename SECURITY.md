# AgentTrace Security Policy

## Project Status

AgentTrace is an experimental security auditing and educational research project. It is not currently intended for production deployment.

## Authorized Use

AgentTrace must only be used in environments owned by the operator or where explicit authorization has been obtained.

The intentionally vulnerable laboratory uses synthetic data and is intended for local security testing.

## Secure Defaults

- Vulnerable HTTP laboratory endpoints are disabled by default.
- Unknown authorization roles and resources are denied.
- Hardened agents enforce document permissions before tool execution.
- Audit comparisons validate authorization evidence.
- Generated reports are excluded from version control.

## Known Limitations

- Authentication uses public demonstration tokens.
- The current agents are simulated agents rather than production LLM integrations.
- The authorization auditor covers a limited synthetic policy matrix.
- Severity classifications are provisional and are not formal CVSS scores.
- Security reports are not digitally signed or encrypted.
- Automated security checks cannot guarantee the absence of vulnerabilities.

## Reporting a Vulnerability

Please use GitHub private vulnerability reporting if enabled for this repository.

Include:

- A description of the security issue.
- The affected component or commit.
- Reproduction steps using synthetic data.
- Potential security impact.
- Suggested remediation, if available.

Do not include real credentials, personal information or confidential third-party data.

Please avoid publicly disclosing sensitive vulnerability details before the issue has been reviewed.

## Responsible Disclosure

Security reports will be reviewed on a best-effort basis. No guaranteed response time or bug bounty payment is currently offered.
