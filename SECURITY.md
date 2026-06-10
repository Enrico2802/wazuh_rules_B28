# Security Policy

## Reporting A Vulnerability

Please do not open a public issue for security-sensitive findings.

If this repository is published under a personal or organization GitHub account, enable GitHub private vulnerability reporting or provide a private contact address in this file before making the repository public.

Include the affected file, rule ID if available, impact, and a minimal reproduction or example event. Do not include real credentials, production logs with personal data, malware samples, or customer data.

## Scope

In scope:

- Incorrect detection logic that can create meaningful blind spots.
- Rules that accidentally expose sensitive data.
- Unsafe deployment instructions.
- Supply-chain or attribution issues in repository content.

Out of scope:

- Expected false positives that only need environment tuning.
- Requests to analyze live malware.
- Vulnerabilities in Wazuh, Sysmon or upstream projects.
