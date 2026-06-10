# Third-Party Notices

This repository contains detection and configuration content derived from or inspired by upstream open-source security projects. Keep these notices when redistributing modified or unmodified copies.

## sigWah

- Project: <https://github.com/SanWieb/sigWah>
- License: GPL-3.0
- Notes: The Wazuh/OSSEC rule corpus and parts of the historical README lineage are based on sigWah-generated Sigma conversions and manual review workflows.

## Sigma Rules

- Project: <https://github.com/SigmaHQ/sigma>
- License: Detection Rule License 1.1
- License text: <https://github.com/SigmaHQ/Detection-Rule-License/blob/main/LICENSE.Detection.Rules.md>
- Notes: Many Wazuh rules preserve Sigma UUIDs, references, titles, false-positive notes and MITRE ATT&CK tags from upstream detection logic. When showing matches produced by these rules, retain supplied author/attribution fields where available.

## SwiftOnSecurity Sysmon Config

- Project: <https://github.com/SwiftOnSecurity/sysmon-config>
- License: Creative Commons Attribution 4.0
- Notes: `ruleset/detection/sysmonconfig.xml` retains the upstream source, version and license header.

## MITRE ATT&CK

- Project: <https://attack.mitre.org/>
- Notes: Rule groups and descriptions reference MITRE ATT&CK tactics, techniques and software identifiers for defensive mapping.
