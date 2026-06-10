#!/usr/bin/env python3
"""Validate repository rule files before publishing."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULESET = ROOT / "ruleset"
RULE_ID_RE = re.compile(r"<rule\b[^>]*\bid=[\"'](\d+)[\"']", re.IGNORECASE)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def normalize_wazuh_xml(text: str) -> str:
    """Make common Wazuh rule text parseable by a strict XML parser.

    Some legacy rules contain Wazuh regex/text values such as ATT&CK or \\\\<3.
    Wazuh accepts these in rule content, while Python's XML parser requires the
    characters to be entity-escaped before parsing.
    """

    text = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#[0-9]+;|#x[0-9a-fA-F]+;)", "&amp;", text)
    return re.sub(r"\\<(?=[^/A-Za-z!?])", r"\\&lt;", text)


def validate_xml(path: Path) -> list[str]:
    text = normalize_wazuh_xml(read_text(path))
    errors: list[str] = []

    try:
        ET.fromstring(text)
        return errors
    except ET.ParseError as direct_error:
        pass

    wrapped = f"<root>\n{text}\n</root>"
    try:
        ET.fromstring(wrapped)
    except ET.ParseError as wrapped_error:
        errors.append(f"{path.relative_to(ROOT)}: XML parse error: {wrapped_error}")

    return errors


def validate_yaml(path: Path) -> list[str]:
    try:
        import yaml  # type: ignore
    except ImportError:
        return []

    try:
        yaml.safe_load(read_text(path))
    except Exception as exc:  # pragma: no cover - PyYAML exception types vary
        return [f"{path.relative_to(ROOT)}: YAML parse error: {exc}"]

    return []


def find_duplicate_rule_ids(xml_files: list[Path]) -> list[str]:
    seen: dict[str, Path] = {}
    duplicates: list[str] = []

    for path in xml_files:
        if path.name == "local_rules.xml":
            continue

        for rule_id in RULE_ID_RE.findall(read_text(path)):
            if rule_id in seen:
                duplicates.append(
                    f"duplicate rule id {rule_id}: "
                    f"{seen[rule_id].relative_to(ROOT)} and {path.relative_to(ROOT)}"
                )
            else:
                seen[rule_id] = path

    return duplicates


def main() -> int:
    xml_files = sorted(RULESET.rglob("*.xml"))
    yaml_files = sorted([*RULESET.rglob("*.yml"), *RULESET.rglob("*.yaml")])

    errors: list[str] = []
    for path in xml_files:
        errors.extend(validate_xml(path))
    for path in yaml_files:
        errors.extend(validate_yaml(path))
    errors.extend(find_duplicate_rule_ids(xml_files))

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validation passed: {len(xml_files)} XML files, {len(yaml_files)} YAML files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
