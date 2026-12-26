# Blueprint: Architecture Patterns (`blueprints/architecture-patterns.md`)

Choose the exact pattern that matches the scope of the skill being built. Never over-engineer a single specialist tool into 10 fake skills, and never cram a 9-department OS into 1 bloated `SKILL.md`.

## Pattern A — 1 Cohesive Portable Skill (Default for Specialist Studios)
**Examples:** `psd-designer`, `photo-to-psd`, `skill-architect`

Use when all workflows share one core domain, data model, or build engine.
- **Core Skill (`skills/<slug>/`):** 100% self-contained (`SKILL.md`, `VERSION`, `CHANGELOG.md`, `LICENSE.md`, `workflows/` or `process/`, `blueprints/` or `references/`, `engine/` or `scripts/`). Never written to at runtime so `install.sh`, `.claude-plugin/`, and Claude.ai `.skill` zips work identically everywhere.
- **OS Wrapper (Repository Root):** Thin cross-agent pointers (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `SKILL.md`, `.cursor/rules/`, `.github/copilot-instructions.md`), canonical rules (`.agents/rules/AGENTS.md`), master dispatch (`ROUTING.md`), `commands/COMMANDS.md`, OS scripts (`scripts/bridge_user_workspace.py`, `self_heal.py`, `cleanup_workspace.py`, `dev_mode.py`), `schemas/`, `governance/`, and `docs/`.

## Pattern B — Two-Tier Multi-Skill Operating System (For Multi-Department Suites)
**Example:** `Apex Marketing OS`

Use when the repository coordinates 3+ distinct domain disciplines that hand off deliverables to one another.
- **Tier A — User-Facing Domain Skills (`skills/` ONLY):** Independent domain skills (`skills/<domain>/SKILL.md`), never copied into `.agents/skills/`.
- **Tier B — Internal Agent Engine Skills (`.agents/skills/` ONLY):** Infrastructure skills (`interact` handoff bus + `self-heal` invariant engine), bridged via `<repo>/.agents/skills.json`, never copied into root `skills/`.
- **Brand / Client Isolation (`brands/`):** Isolated per-client containers (`brands/<slug>/`) with `<repo>/brands/.active_brand.json` reset to `{"active_brand": null}` on every clean release.
- **Automated Domain Evals (`evals/`):** Per-skill golden sets and scoring rubrics verified via `<repo>/scripts/run_evals.py --all`.
