# Workflow: Plan an Existing Skill Upgrade (`skill-planner/workflows/plan-upgrade.md`)

Use this workflow when planning an upgrade, refactor, or major new version of an existing skill repository.

## Step 1 — Run Upgrade Inspector Before Planning
If working locally, run:
```bash
python -B skills/skill-audit/engine/audit_skill.py --inspect --target <existing-repo>
```
Read the inspector output carefully before writing the plan:
- **Already Present:** Existing `SKILL.md`, docs, manifests, scripts, and dot-folders.
- **Native Checkers Found:** e.g., `<repo>/tools/check_release.py`, `<repo>/engine/doctor.py`, `<repo>/evals/run_acceptance.sh` — read every native checker so the upgrade plan explicitly preserves 100% compatibility with them.
- **Monolith Risk:** Flag any `SKILL.md` exceeding 120 lines or ~2,500 tokens for progressive-disclosure splitting (optionally using Readme Studio Skill Doctor).

## Step 2 — Draft Surgical Upgrade Plan
1. Confirm Runtime Surface (`local` / `web` / `both`), Target Agents, and whether SemVer stays locked or is intentionally bumping.
2. List exact `[NEW]`, `[MODIFY]`, and `[DELETE]` file actions — zero unnecessary rewrites of working native engine code.
3. Specify how existing native checkers plug into `scripts/dev_mode.py release-check`.

## Step 3 — Checkpoint 1 Harsh Plan Audit & Approval
Run `skill-audit`'s `workflows/audit-plan.md` (1x–2x) to verify zero breaking changes, optionally share `plan.md` in **Readme Studio MCP** (`open_markdown_in_readme`), and wait for explicit approval before `skill-edit` executes.
