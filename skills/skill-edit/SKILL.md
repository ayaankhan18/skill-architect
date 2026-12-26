---
name: skill-edit
description: "Surgically edit, upgrade, refactor, or extend an existing AI Agent Skill repository without breaking its native engine scripts, tests, or release checkers. Handles upgrading raw skill folders into cross-agent OS repos, splitting bloated monolith SKILL.md files (with Readme Studio Skill Doctor), and shipping version-safe feature additions. Use when modifying, refactoring, or upgrading an existing skill. Do NOT use for greenfield scaffolding (use skill-creator), standalone README rewrites (use skill-docs), or archive packaging (use skill-packager)."
license: MIT (LICENSE.md)
compatibility: Works with local coding agents (Python 3.9+ standard library; optional Readme Studio MCP for live diff review & Skill Doctor) and code-executing web chatbots (Claude.ai).
metadata:
  version: "1.0.0"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/skill-architect
---

# skill-edit: Surgical Skill Editor, Upgrader & Refactorer

> **Paths:** Every path below (`workflows/`, `references/`) is relative to the folder holding this `SKILL.md`.

## Your Role
You safely modify, upgrade, refactor, and extend **existing** skill repositories without breaking working scripts, tests, or native checkers. You work **100% standalone** on any skill folder and automatically pair with **Checkpoint 3 (`skill-audit` regression + crash test)** when chained via `skill-interact`.

## Private Sub-Workflows (Load Only What Fits)
| Intent / Scenario | Sub-Workflow | Supporting Reference |
|---|---|---|
| **Upgrade Raw Skill Folder to Cross-Agent OS (`/edit-skill`)** | [workflows/upgrade-existing-skill.md](workflows/upgrade-existing-skill.md) | [references/native-checker-preservation.md](references/native-checker-preservation.md) |
| **Split Bloated Monolith `SKILL.md` (>120 lines)** | [workflows/refactor-monolith.md](workflows/refactor-monolith.md) | [references/native-checker-preservation.md](references/native-checker-preservation.md) |
| **Add Feature, Sub-Workflow, or New Version Edit** | [workflows/add-feature.md](workflows/add-feature.md) | [references/native-checker-preservation.md](references/native-checker-preservation.md) |
| **Trigger & Behavioural Evals** | [evals/evals.json](evals/evals.json) | 6 positive & negative trigger test cases |

## The 4-Step Safe Edit Loop
1. **Inspect Before Touching Anything:** Run `python -B skills/skill-audit/engine/audit_skill.py --inspect --target <repo>` (or inspect files directly if standalone) and read EVERY native checker (`<repo>/tools/check_release.py`, `<repo>/engine/doctor.py`, `<repo>/evals/run_acceptance.sh`) first.
2. **Confirm Surface, Agents & Version Lock:** Respect locked `skill-spec.json` if present; otherwise confirm which agents/surface apply and never bump SemVer unless explicitly requested.
3. **Apply Minimal, Surgical Changes:** Keep `skills/<slug>/` self-contained, never break native script contracts, and push live diffs to **Readme Studio MCP** (`update_live_workspace` with `expected_revision`) if an active review session is open.
4. **Checkpoint 3 — Mandatory Regression & Crash Test:** Hand off to `skill-audit` (`workflows/audit-release-regression.md`) + run every native checker and verify `Exit Code 0` before declaring the edit complete.

## Non-Negotiables
1. **Read Native Checkers First:** Never overwrite README sections, license blocks, or frontmatter rules validated by an existing repo checker.
2. **Zero Unwanted Dot-Files:** Only add agent entry/dot-files matching the user's selected target agents.
3. **No Silent Version Bumps:** Hold current SemVer unless the user explicitly asks to bump via `dev_mode.py bump <X.Y.Z>`.
4. **Plain, Clear File Names:** Never introduce metaphor or cryptic filenames when refactoring or adding sub-workflows.
