# Workflow: Upgrade an Existing Skill (`skill-edit/workflows/upgrade-existing-skill.md`)

Use this SOP when upgrading any existing raw skill folder (`<path-to-existing-skill>`) into a cross-agent OS repository without breaking native code.

## Step 1 — Run Upgrade Inspector & Read Native Checkers First
```bash
python -B skills/skill-audit/engine/audit_skill.py --inspect --target <existing-repo>
```
Follow [../references/native-checker-preservation.md](../references/native-checker-preservation.md):
- Read every native checker discovered (`<repo>/tools/check_release.py`, `<repo>/engine/doctor.py`, `<repo>/scripts/selftest.py`, `<repo>/evals/run_acceptance.sh`) before making edits.
- Record all constraints (exact README tree headings, allowed frontmatter keys, byte-identical license rules, banned strings).

## Step 2 — Confirm Surface & Target Agents
If no `skill-spec.json` exists yet, confirm:
- **Runtime Surface:** `Both` / `Local Coding Agents Only` / `Web Chatbots Only`.
- **Target Coding Agents:** `All major agents` or exact subset (`claude`, `antigravity`, `cursor`, `codex`, `gemini`, `copilot`) so zero unwanted dot-folders are added.

## Step 3 — Wrap Surgically Without Breaking Portability
1. Keep `skills/<slug>/` 100% self-contained and leave working native engine scripts untouched unless fixing a verified bug.
2. Add `.agents/rules/AGENTS.md`, `ROUTING.md`, `commands/COMMANDS.md`, root `SKILL.md` (single-line `"Use ONLY... Do NOT use..."` description), and **only** the selected agent pointers.
3. Add OS scripts (`scripts/bridge_user_workspace.py` for Local/Both, `self_heal.py`, `cleanup_workspace.py`, `dev_mode.py`) wiring every native checker straight into `dev_mode.py release-check`.
4. Delegate flagship README, Mermaid docs & dual licensing polish to `skill-docs` (or update them cleanly in standalone mode).

## Step 4 — Checkpoint 3 Regression Audit
Run `skill-audit` (`workflows/audit-release-regression.md` + `crash_test_skill.py` + Readme Studio MCP when connected) and every native checker, confirming `Exit Code 0`.
