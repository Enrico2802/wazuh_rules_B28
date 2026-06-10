# Wazuh Rules B28

Wazuh Rules B28 is a curated ruleset for Wazuh/OSSEC environments. It bundles Windows detection rules, Sysmon coverage, optional AI-tool governance rules, and a small ISO 27001 SCA baseline for Windows and Linux endpoints.

The repository is prepared for direct GitHub publication and operational use: all deployable content lives under `ruleset/`, and CI validation is available through `scripts/validate_repo.py`.

## Contents

```text
ruleset/
  detection/
    ossec-rules/       Wazuh/OSSEC XML detection rules
    sysmonconfig.xml   Sysmon configuration for Windows endpoints
  compliance/
    sca-policies/      Wazuh SCA compliance policies
scripts/
  validate_repo.py     Local XML/YAML repository validation
```

| Path | Purpose |
| --- | --- |
| `ruleset/detection/ossec-rules/local_rules.xml` | Bundled Wazuh rule file for a quick start. |
| `ruleset/detection/ossec-rules/windows/sysmon/` | Sysmon-focused detection rules. |
| `ruleset/detection/ossec-rules/windows/process_creation/` | Process creation and command-line detections. |
| `ruleset/detection/ossec-rules/windows/powershell/` | PowerShell Operational log detections. |
| `ruleset/detection/ossec-rules/windows/builtin/` | Windows Security/System/Application event detections. |
| `ruleset/detection/ossec-rules/windows/ai_tools/` | Optional rules for AI tools, MCP servers and risky agent modes. |
| `ruleset/compliance/sca-policies/` | Lightweight ISO 27001-oriented SCA baselines. |

## Quick Start

1. Back up existing local rules on the Wazuh manager:

```bash
sudo cp /var/ossec/etc/rules/local_rules.xml /var/ossec/etc/rules/local_rules.xml.bak
```

2. Copy the bundled ruleset:

```bash
sudo cp ruleset/detection/ossec-rules/local_rules.xml /var/ossec/etc/rules/local_rules.xml
sudo chown root:wazuh /var/ossec/etc/rules/local_rules.xml
sudo chmod 640 /var/ossec/etc/rules/local_rules.xml
```

If you already maintain custom rules, do not replace them blindly. Add the rules from `local_rules.xml` to your existing local rule file or deploy this ruleset as a separate file, for example `/var/ossec/etc/rules/wazuh_rules_b28.xml`.

3. Test and restart Wazuh:

```bash
sudo /var/ossec/bin/wazuh-logtest
sudo systemctl restart wazuh-manager
```

## Windows Agent Setup

Many rules depend on Sysmon fields such as `win.eventdata.Image`, `win.eventdata.CommandLine`, `win.eventdata.TargetObject`, `win.eventdata.ImageLoaded` and `win.eventdata.DestinationIp`.

Install Sysmon with the bundled configuration:

```powershell
Sysmon64.exe -accepteula -i ruleset\detection\sysmonconfig.xml
```

Update an existing Sysmon installation:

```powershell
Sysmon64.exe -c ruleset\detection\sysmonconfig.xml
```

Enable the required event channels in the Wazuh agent configuration:

```xml
<localfile>
  <location>Microsoft-Windows-Sysmon/Operational</location>
  <log_format>eventchannel</log_format>
</localfile>

<localfile>
  <location>Microsoft-Windows-PowerShell/Operational</location>
  <log_format>eventchannel</log_format>
</localfile>
```

Restart the Windows agent:

```powershell
Restart-Service -Name wazuh
```

Windows `System`, `Application` and `Security` channels are commonly collected already. For the `builtin` rules, make sure your Windows Audit Policy produces the required security events, especially for logons, account management, directory service changes and object access.

## SCA Policies

The SCA policies are in:

```text
ruleset/compliance/sca-policies/windows/iso27001_windows_client.yml
ruleset/compliance/sca-policies/linux/iso27001_linux_server.yml
```

Deploy them according to your Wazuh SCA setup and test first on a small group. Some checks use command-based collection, so centrally pushed SCA policies may require `sca.remote_commands=1` in `local_internal_options.conf`. Treat that as a deliberate security decision because remote commands increase manager-to-agent trust requirements.

## AI Tool Rules

The optional AI-tool rules can help identify:

| Rule file | Focus |
| --- | --- |
| `win_ai_tools_inventory.xml` | Installed AI tools through Syscollector package inventory. |
| `win_ai_agent_risky_modes.xml` | Risky Codex/Claude agent modes and configuration changes. |
| `win_ai_network_egress.xml` | Network connections from AI and agent processes. |
| `win_ai_portable_execution.xml` | AI tools started from downloads, temp paths, venvs or developer directories. |
| `win_ai_mcp_server_execution.xml` | MCP server and connector execution. |

These rules are intended for governance and visibility. Tune them to your organization before enabling high-volume alerting.

## Validate Locally

Run the repository validator before publishing or opening a pull request:

```bash
python scripts/validate_repo.py
```

The script validates XML well-formedness, wraps Wazuh rule fragments where needed, checks SCA YAML syntax when PyYAML is installed, and detects duplicate Wazuh rule IDs.

## Security Notes

This repository contains detection and compliance content only. It does not include malware samples, secrets, credentials or production configuration. Before publishing your own fork, still run a secret scan and review all local changes.

If you report a security issue in this repository, please avoid public issues and follow [SECURITY.md](SECURITY.md).

## Attribution And Licensing

This repository contains material derived from or inspired by the following upstream projects:

| Component | Upstream | License |
| --- | --- | --- |
| sigWah-generated Wazuh/OSSEC rules and documentation lineage | <https://github.com/SanWieb/sigWah> | GPL-3.0 |
| Sigma detection logic references | <https://github.com/SigmaHQ/sigma> | Detection Rule License 1.1 |
| Sysmon configuration | <https://github.com/SwiftOnSecurity/sysmon-config> | Creative Commons Attribution 4.0 |

See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for details. Keep upstream attribution intact when reusing or redistributing these rules.
