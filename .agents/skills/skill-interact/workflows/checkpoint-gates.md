# Workflow: Recurring `skill-audit` Checkpoint Gates (`skill-interact/workflows/checkpoint-gates.md`)

`skill-audit` is both a standalone skill AND a mandatory quality gate wired into 3 lifecycle checkpoints.

## Checkpoint 1 — Post-Plan Harsh Audit (1x; 2x Max If Flaws Found)
- **Trigger:** Immediately after `skill-planner` drafts `plan.md` + `skill-spec.json` and before `skill-creator` or `skill-edit` touches any repo files.
- **Action:** Run `skills/skill-audit/workflows/audit-plan.md`:
  - Pass 1 checks: 1-Skill Standalone Test (no useless half-skills), clear human-understandable file names (zero metaphor jargon), zero trigger overlap, surface/agent hygiene (`local`/`web`/`both`), and realistic verification steps.
  - If Pass 1 finds any **Critical** or **High** flaw, route back to `skill-planner` to tighten the plan, then run **Pass 2** to confirm every flaw is resolved.
  - Optional: publish `plan.md` to **Readme Studio MCP** (`open_markdown_in_readme`) so the user can visually review & comment before execution.

## Checkpoint 2 — Post-Build Audit & Crash Test
- **Trigger:** Immediately after `skill-creator` finishes building a new skill (and `skill-docs` / `skill-evals` if part of the run).
- **Action:** Run `skills/skill-audit/workflows/audit-repo-and-crash-test.md` + `audit-naming-and-architecture.md`:
  - Tier 1 (**Readme Studio MCP**, when connected): live `create_live_workspace` (single call for repos < 1 MB) + `analyze_skill_workspace` (`0` missing refs, `0` orphans, `0` render errors, optimal tokens).
  - Tier 2 (Offline Python): `audit_skill.py --target <repo>` + `crash_test_skill.py --target <repo>`.
  - Route any failures to `skill-edit` or `skill-docs`, then re-verify before allowing `skill-packager` to run.

## Checkpoint 3 — Post-Edit & Pre-Release Regression Gate
- **Trigger:** Immediately after `skill-edit` upgrades/refactors an existing skill, or before releasing a new version via `skill-packager`.
- **Action:** Run `skills/skill-audit/workflows/audit-release-regression.md`:
  - Re-run all native repo checkers + `audit_skill.py` + `crash_test_skill.py` + `dev_mode.py release-check`.
  - Confirm version alignment, synced dual `LICENSE.md`, clean `.gitignore`, and `open_comments = 0` in Readme Studio MCP (if an active live session exists).
