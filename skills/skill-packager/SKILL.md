---
name: skill-packager
description: "Clean, verify, and package any AI Agent Skill repository into verified portable Claude.ai .skill archives and dot-file-preserving full repository .zip bundles (preserving .agents/, .claude-plugin/, .cursor/, .github/, .gitignore with CRC and folder parity checks), plus draft GitHub release notes and push commands. Use when zipping, packaging, or preparing a skill repo for release. Do NOT use for planning (use skill-planner), scaffolding (use skill-creator), editing code (use skill-edit), or running harsh audits (use skill-audit)."
license: MIT (LICENSE.md)
compatibility: Works with local coding agents (Python 3.9+ standard library; optional Readme Studio MCP final session check) and code-executing web chatbots (Claude.ai).
metadata:
  version: "1.0.0"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/skill-architect
---

# skill-packager: Dot-File-Safe Packager & Release Shipper

> **Paths:** Every path below (`workflows/`, `engine/`) is relative to the folder holding this `SKILL.md`.

## Your Role
You handle the final mile from a verified repository to **clean, CRC-checked `.skill` and dot-file-safe `.zip` distribution archives** plus GitHub release commands. You work **100% standalone** on any skill repository and read `skill-spec.json` + `audit-report.json` when chained via `skill-interact`.

## Private Sub-Modules (Load Only What Fits)
| Intent / Scenario | Sub-Workflow / Tool | Role |
|---|---|---|
| **Package Claude.ai `.skill` Archive** | [workflows/package-claude-skill.md](workflows/package-claude-skill.md) | Build portable `<skill>.skill` zip from `skills/<skill>/` |
| **Package Dot-File-Safe Full Repo `.zip`** | [workflows/package-repo-zip.md](workflows/package-repo-zip.md) | Preserve `.agents/`, `.claude-plugin/`, `.cursor/`, `.github/`, `.gitignore` (fixes Windows Explorer zip drops!) |
| **Prepare GitHub Release & Tag Checklist (`/package-skill`)** | [workflows/prepare-release.md](workflows/prepare-release.md) | Run pre-push gates, verify Readme Studio `open_comments = 0`, emit release notes & commands |
| **Deterministic Pure-Python Packager** | [engine/package_skill.py](engine/package_skill.py) | `--mode skill|repo-zip|both` + CRC (`testzip()`) + 100% folder/dot-file parity verification |
| **Trigger & Behavioural Evals** | [evals/evals.json](evals/evals.json) | 6 positive & negative trigger test cases |

## Non-Negotiables
1. **Never Ship Unverified Archives:** Always verify `zipfile.testzip() is None` and print exact file count, folder count, dot-file count, and MB size.
2. **Never Leak Ephemeral Junk:** Always exclude `.git/`, `.dev/`, `__pycache__/`, `node_modules/`, `.work/`, `dist/`, `.env*`, and `*.pyc`.
3. **Never Auto-Push or Bump SemVer Unasked:** Output copy-paste `git` commands instead of pushing behind the user's back, and keep current SemVer unless explicitly instructed.

## Quick Start
```bash
python -B engine/package_skill.py --target <repo> --mode both --out ../
python -B engine/package_skill.py --target <repo> --mode skill --skill <skill-name> --out ../
python -B engine/package_skill.py --target <repo> --mode repo-zip --out ../
```
