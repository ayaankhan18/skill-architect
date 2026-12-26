---
name: skill-self-heal
description: "Autonomous diagnostic, self-healing, and invariant recovery engine for the skill-architect Two-Tier OS. Lives strictly inside .agents/skills/ to detect non-zero script exit codes, Two-Tier skill boundary leaks, missing directories, Windows UTF-8 or path portability bugs, AST syntax errors, and SemVer drift, applying deterministic idempotent repairs without stalling. Do NOT use for feature planning, copy authoring, or skill packaging."
metadata:
  tier: agent-engine
  canonical_dir: .agents/skills/skill-self-heal/
  version: "1.0.0"
---

# Skill Self-Healing Engine (`skill-self-heal`)

`skill-self-heal` lives strictly inside `.agents/skills/` (Tier B) and safeguards operational health across the entire `skill-architect` repository and any target skill being verified.

## Zero-Deflection Mandate
When any Python script, validator, or release check exits non-zero (`Exit Code 1`):
1. **Never stall or dump raw tracebacks** onto the user without a root-cause diagnosis.
2. **Triage immediately** using [workflows/runtime-triage.md](workflows/runtime-triage.md) and [workflows/invariant-repair.md](workflows/invariant-repair.md).
3. **Apply an idempotent fix**, re-run `python -B scripts/self_heal.py` (or the failing checker), and report the verified result honestly (never claim an unrun command passed).

## Autonomous Trigger Matrix

| Failure Pattern | Root Cause | Recovery Action |
|---|---|---|
| Misplaced skill folder across `skills/` vs `.agents/skills/` | Cross-copied Tier A or Tier B skill | Enforce strict Two-Tier boundary: 7 Tier A skills in `skills/`, 2 Tier B skills in `.agents/skills/`, bridged via `.agents/skills.json`. |
| `UnicodeEncodeError: 'charmap' codec can't encode...` | Windows CP1252 console default | Add `sys.stdout.reconfigure(encoding="utf-8", errors="replace")` guard at script entry. |
| `bash -n` fails on Windows absolute path | Passing `C:\Users\...` to WSL/Git Bash | Pass POSIX-normalized relative path (`rel.replace(os.sep, "/")`) with `cwd=ROOT`. |
| Missing invariant directory or `.gitkeep` | Manual cleanup or partial copy | Run `python -B scripts/self_heal.py` to restore structure cleanly. |
| Version drift across `VERSION`, `SKILL.md`, `plugin.json`, `README.md` | Partial edit to one manifest | Inspect via `python -B scripts/dev_mode.py status` and align without unapproved bumps. |
| Invalid JSON or Python AST syntax error | Truncated edit or unescaped quote | Locate exact line via `ast.parse` / `json.load`, patch cleanly, and re-verify. |

## Internal Workflows
- [workflows/runtime-triage.md](workflows/runtime-triage.md) — Step-by-step non-zero exit code diagnosis & Windows portability patching
- [workflows/invariant-repair.md](workflows/invariant-repair.md) — Two-Tier boundary, directory, `.gitkeep`, and manifest repair SOP
