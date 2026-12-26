# Workflow: Upgrade an Existing Skill (`workflows/upgrade-existing-skill.md`)

Use this SOP when upgrading an existing raw skill folder (like `psd-designer` or `photo-to-psd`) without breaking any existing engine scripts, tests, or release checkers.

## Step 1 — Run Upgrade Inspector First (`--inspect`)
```bash
python3 engine/audit_skill.py --inspect --target <existing-repo>
```
Read the inspector report carefully before writing a single file:
- **Already Exists:** Existing `SKILL.md`, `README.md`, `LICENSE.md`, `VERSION`/`package.json`, `evals/`, dot-folders.
- **Native Checkers Found:** e.g., `<repo>/tools/check_release.py`, `<repo>/engine/doctor.py`, `<repo>/scripts/selftest.py`, `<repo>/evals/run_acceptance.sh` — **read every native checker first** so you never violate its rules (banned words, exact README tree regex, byte-identical licence blocks, frontmatter allowlists).
- **Missing OS Pieces:** Only add what is genuinely missing and matches the user's chosen runtime surface & target agents!

## Step 2 — Confirm Surface & Target Agents
Ask the 2 permanent mandatory questions from `blueprints/intake-qa-principles.md` (if not already stated):
- **Surface:** `Local Agents Only` / `Web Chatbots Only` / `Both`
- **Target Agents:** `All major agents` or specific subset (`claude`, `antigravity`, `cursor`, `codex`, `gemini`, `copilot`) so no unwanted dot-folders are added.

## Step 3 — Wrap Surgically Without Breaking Portability
1. Keep `skills/<slug>/` 100% self-contained and never edit working engine code unless fixing a verified bug.
2. Add `.agents/rules/AGENTS.md`, `ROUTING.md`, `commands/COMMANDS.md`, root `SKILL.md` (single-line YAML `description:` + `"Do NOT use..."` boundary), and **only** the entry/dot files for the selected agents.
3. Add OS scripts (`scripts/bridge_user_workspace.py` for Local/Both, `self_heal.py`, `cleanup_workspace.py`, `dev_mode.py`) — wiring any native checker (like `<repo>/tools/check_release.py`) directly into `dev_mode.py release-check`.
4. Add `schemas/`, `governance/`, `docs/`, upgrade `README.md` (`alt=""` hero badges, preserving native `## Project structure` tree if required), and sync dual `LICENSE.md` with the User Responsibility disclaimer (keep existing SemVer unless asked to bump).

## Step 4 — Audit with Readme Studio MCP + Native Gates
Run `workflows/audit-and-heal.md` (leveraging Readme Studio MCP's full toolset — including **Skill Doctor** if the existing `SKILL.md` is a bloated monolith or **Trace X-Ray** if `.jsonl` traces exist) plus every native checker, and confirm `Exit 0`.
