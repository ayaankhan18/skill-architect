# Reference: Architecture Patterns (`skill-planner/references/architecture-patterns.md`)

Choose the exact pattern that matches the scope of the skill being planned. Never over-engineer a single specialist tool into multiple fake skills, and never cram a multi-department suite into one bloated `SKILL.md`.

## Pattern A — 1 Cohesive Portable Skill (Default for Specialist Studios)
*(Illustrative example only — do not hardcode or depend on any specific repository: e.g., a single-engine design, conversion, or data studio.)*

Use when all workflows share one core domain, data model, or build engine:
- **Core Skill (`skills/<skill-name>/`):** 100% self-contained (`SKILL.md`, `VERSION`, `CHANGELOG.md`, `LICENSE.md`, private `workflows/`, `references/`, `engine/`, `evals/`). Never written to at runtime so `install.sh`, `.claude-plugin/`, and Claude.ai `.skill` zips stay portable.
- **OS Wrapper (Repository Root):** Thin cross-agent pointers for ONLY the user's selected agents, canonical `.agents/rules/AGENTS.md`, `ROUTING.md`, `commands/COMMANDS.md`, OS scripts (`scripts/`), `schemas/`, `governance/`, and `docs/`.

## Pattern B — Two-Tier Multi-Skill Operating System (For Collaborating Suites)
*(Illustrative example only — do not hardcode or depend on any specific repository: e.g., a multi-department suite or a multi-stage skill engineering OS like this `7 Tier A + 2 Tier B` repository.)*

Use when the repository coordinates 3+ genuinely standalone user-facing disciplines:
- **Tier A — User-Facing Skills (`skills/` ONLY):** Every skill must pass the **1-Skill Standalone Test** (useful even when installed alone) with private internal sub-workflows and zero trigger overlap.
- **Tier B — Internal Agent Engine Skills (`.agents/skills/` ONLY):** `interact` handoff bus + `self-heal` invariant recovery, bridged via `.agents/skills.json`. Never cross-copied into `skills/`.
- **Optional Handoffs:** Shared JSON specs (`skill-spec.json`, `audit-report.json`, etc.) connect skills when chained while degrading silently to Standalone Mode when any skill runs solo.
