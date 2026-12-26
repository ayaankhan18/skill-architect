# Decision Log — `skill-audit` (`governance/skill-audit/DECISION-LOG.md`)

- **ADR-001 — Dual-Tier Verification (Readme Studio MCP + Offline Engines):** Combines dynamic Readme Studio MCP analysis (Tier 1) with zero-dependency offline `audit_skill.py` and adversarial `crash_test_skill.py` (Tier 2) so audits work everywhere including CI.
- **ADR-002 — File Naming & Anti-Hardcoding Enforcement:** Flags unclear/metaphor filenames and enforces plain, self-explanatory naming across plans and repositories.
