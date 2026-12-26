# Workflow: Plan a Two-Tier Multi-Skill OS (`skill-planner/workflows/plan-multi-skill-os.md`)

Use this workflow when planning a suite of 3+ collaborating domain skills (Pattern B — Two-Tier Multi-Skill Operating System).

## Step 1 — Enforce the 1-Skill Standalone Test
Before accepting any proposed skill into Tier A (`skills/`):
- Ask: *"If a user installs ONLY this one skill and nothing else, does it produce a complete, genuinely useful result?"*
- **If NO** (e.g., a spec-only or intake-only half-step): merge it into the owning skill as a private sub-workflow instead of making a separate skill.
- **If YES:** Give it a distinct Tier A folder (`skills/<name>/`) with non-overlapping trigger phrasing.

## Step 2 — Define Strict Two-Tier Boundaries
- **Tier A (`skills/` ONLY):** User-facing standalone skills, each with its own private `workflows/`, `references/`, `engine/`, `VERSION`, `CHANGELOG.md`, and synced `LICENSE.md`.
- **Tier B (`.agents/skills/` ONLY):** At most 2 internal engine skills (`interact` handoff bus + `self-heal` invariant/error recovery), bridged via `.agents/skills.json`.
- **Handoff Contracts:** Define the exact optional JSON/Markdown artifacts passed between Tier A skills AND confirm every skill degrades gracefully in Standalone Mode when upstream artifacts are absent.
- **Recurring Quality Gates:** Specify exact checkpoints where an audit/simulation skill fires automatically (e.g., post-plan 1x–2x, post-build, post-edit/pre-release).

## Step 3 — Phased Rollout & Checkpoint 1 Harsh Plan Audit
1. Break implementation into safe, verifiable phases (Foundation/Tier B -> Core Tier A -> Quality/Shipping Tier A -> Root OS Integration & Verification).
2. Run `skill-audit`'s `workflows/audit-plan.md` (1x–2x) to verify zero trigger overlap across all planned `SKILL.md` descriptions, clear filenames, and zero bloat.
3. Optionally publish `plan.md` to **Readme Studio MCP** (`open_markdown_in_readme`) for visual Highlight-to-Comment review before execution.
