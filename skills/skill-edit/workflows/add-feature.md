# Workflow: Add Feature or New-Version Edit (`skill-edit/workflows/add-feature.md`)

Use this SOP when adding a new sub-workflow, flag, script, or preparing a new version of an already-structured skill repository.

## Step 1 — Read Target Contracts First
1. Read `.agents/rules/AGENTS.md`, `ROUTING.md`, the target `SKILL.md`, and any native checkers ([../references/native-checker-preservation.md](../references/native-checker-preservation.md)).
2. Check if the user explicitly requested a version bump. If **not**, keep current SemVer untouched; if **yes**, plan the unified bump via `scripts/dev_mode.py bump <X.Y.Z>` only after edits pass.

## Step 2 — Implement Cleanly & Keep Docs Synchronized
1. Add new sub-workflows or scripts using plain, self-explanatory filenames inside the owning skill's folder (never cross-copy across Tier A and Tier B).
2. Link every new Markdown file from the owning `SKILL.md` (and `ROUTING.md` / `docs/` when user-facing) so zero orphans appear.
3. Update `CHANGELOG.md` when preparing a real version release.

## Step 3 — Checkpoint 3 Regression & Crash Test
Run `skill-audit` (`workflows/audit-release-regression.md`), including `audit_skill.py`, `crash_test_skill.py`, all native checkers, and optional live **Readme Studio MCP** diff review (`update_live_workspace` with `expected_revision`).
