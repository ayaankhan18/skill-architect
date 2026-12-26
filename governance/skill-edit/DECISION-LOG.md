# Decision Log — `skill-edit` (`governance/skill-edit/DECISION-LOG.md`)

- **ADR-001 — Native Checker Preservation First:** Requires running `audit_skill.py --inspect` and reading every native release checker before editing an existing skill repo so zero native contracts break.
- **ADR-002 — Mandatory Checkpoint 3 Regression Gate:** Routes every completed upgrade, monolith split, or feature edit through `skill-audit` (`audit-release-regression.md`) + `crash_test_skill.py`.
