# Contributing

Thanks for improving this ruleset.

## Rule Changes

- Keep changes focused on one detection area per pull request.
- Preserve existing rule IDs unless a collision or broken mapping requires a change.
- Keep upstream Sigma UUIDs, references and false-positive notes when present.
- Add tuning notes when a rule is likely to be noisy.
- Test changes with `wazuh-logtest` before using them in production.

## Validation

Run:

```bash
python scripts/validate_repo.py
```

The validator checks XML/YAML syntax and duplicate Wazuh rule IDs.

## Security And Privacy

Do not commit production logs, malware samples, credentials, API tokens, customer data or screenshots containing sensitive data.
