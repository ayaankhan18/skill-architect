# Architecture Decision Log (`governance/skill-architect/DECISION-LOG.md`)

## ADR-001 — Strict Two-Tier Multi-Skill OS (`7 Tier A + 2 Tier B`)
- **Status:** Accepted
- **Decision:** Structure `skill-architect` into **7 standalone-first Tier A skills** (`skills/`: `skill-planner`, `skill-architect`, `skill-edit`, `skill-docs`, `skill-evals`, `skill-audit`, `skill-packager`) and **2 Tier B internal engine skills** (`.agents/skills/`: `skill-interact`, `skill-self-heal`), bridged via `.agents/skills.json`.
- **Rationale:** Every Tier A skill passes the **1-Skill Standalone Test** (useful even when installed alone), while `skill-interact` chains them seamlessly via optional `skill-spec.json` / `audit-report.json` handoffs.

## ADR-002 — 3 Recurring `skill-audit` Checkpoints + Adversarial Crash Testing
- **Status:** Accepted
- **Decision:** Wire `skill-audit` to fire at 3 checkpoints: Post-Plan (1x–2x harsh audit), Post-Build (harsh audit + `crash_test_skill.py` + naming/architecture check), and Post-Edit / Pre-Release (regression + native checker verification).
- **Rationale:** Catches over-engineering before coding, catches unhandled script tracebacks and Windows path bugs before shipping, and enforces plain file naming.

## ADR-003 — End-to-End Dynamic Readme Studio MCP & Zero Repo Litter
- **Status:** Accepted
- **Decision:** Integrate **Readme Studio MCP** dynamically from Stage 1 (`skill-planner`) through Stage 7 (`skill-packager`), loading `readme://skills/readme-collab` without hardcoding to a single check and keeping `session_id`/`write_token` strictly in memory (zero `.readme/` folders inside repos).
- **Rationale:** Unlocks live visual plan review, Flow Maps, 1,000-file audits, and Highlight-to-Comment iteration while keeping Git repositories spotless.

## ADR-004 — Environment-Aware References (Scan-Then-Confirm vs Ask-in-Chat)
- **Status:** Accepted
- **Decision:** Local Coding Agents scan Plane 2 (`~/Downloads/<Hub>/<slug>/reference/`) and **always ask confirmation before binding**; Web Chatbots (`Claude.ai`) skip Plane 2 and use pure Ask-in-Chat.
