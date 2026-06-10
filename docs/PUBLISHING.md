# Publishing Checklist

Use this checklist before making the repository public on GitHub.

## Local Checks

```bash
python scripts/validate_repo.py
```

Review the output of a local secret scan. At minimum, search for common credential patterns:

```bash
rg -n -i "(api[_-]?key|token|secret|password\s*=|bearer |private[_-]?key|client_secret|aws_secret_access_key)" .
```

Expected matches may appear inside detection rules or documentation. Real credentials must be removed and rotated before publishing.

## GitHub Setup

```bash
git init -b main
git add .
git commit -m "Prepare Wazuh ruleset for GitHub publication"
git remote add origin https://github.com/<OWNER>/<REPOSITORY>.git
git push -u origin main
```

Before switching the repository to public:

- Enable secret scanning if your GitHub plan supports it.
- Enable Dependabot alerts for GitHub Actions.
- Enable private vulnerability reporting or add a private contact address in `SECURITY.md`.
- Confirm that the license and third-party notices fit your intended redistribution model.

## Suggested Repository Metadata

- Description: `Curated Wazuh/OSSEC ruleset with Sysmon, Windows, AI-tool governance and ISO 27001 SCA content`
- Topics: `wazuh`, `ossec`, `sysmon`, `sigma`, `detection-engineering`, `windows-security`, `sca`, `iso27001`
