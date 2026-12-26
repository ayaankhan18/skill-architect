# Suite Architecture Decision Log (`governance/suite/DECISION-LOG.md`)

## ADR-001 — Strict Two-Tier Multi-Skill OS (`7 Tier A + 2 Tier B`)
- **Status:** Accepted
- **Decision:** Structure the `skill-architect` umbrella repository into **7 standalone-first Tier A skills** (`skills/`: `skill-planner`, `skill-creator`, `skill-edit`, `skill-docs`, `skill-evals`, `skill-audit`, `skill-packager`) and **2 Tier B internal engine skills** (`.agents/skills/`: `skill-interact`, `skill-self-heal`), bridged via `.agents/skills.json`.
- **Rationale:** Keeps the umbrella repo name distinct from the inner greenfield builder (`skill-creator`), ensures every Tier A skill passes the **1-Skill Standalone Test**, and connects them smoothly via optional JSON handoffs when installed together.

## ADR-002 — 3 Recurring `skill-audit` Checkpoints + Adversarial Crash Testing
- **Status:** Accepted
- **Decision:** Wire `skill-audit` to fire at Post-Plan (1x–2x harsh audit), Post-Build (harsh audit + `crash_test_skill.py` + naming/architecture check), and Post-Edit / Pre-Release (regression + native checker verification).

## ADR-003 — End-to-End Dynamic Readme Studio MCP & Zero Repo Litter
- **Status:** Accepted
- **Decision:** Integrate **Readme Studio MCP** dynamically from Stage 1 (`skill-planner`) through Stage 7 (`skill-packager`), loading `readme://skills/readme-collab` without hardcoding to a single check and keeping `session_id`/`write_token` strictly in memory (zero `.readme/` folders inside repos).

## ADR-004 — Zero Hardcoded Personal Repo Examples
- **Status:** Accepted
- **Decision:** Use clean generic placeholders (`<skill-name>`, `../<your-skill-repo>`, `<Hub Name>`) across all CLI commands and skill instructions so AI agents never confuse example repos with dependencies.
