# Workflow: Inter-Skill Handoff Protocol (`skill-interact/workflows/handoff-protocol.md`)

## 1. Handoff Artifacts (Optional When Standalone, Shared When Chained)

| Artifact | Producer | Consumers | Storage Location |
|---|---|---|---|
| `plan.md` | `skill-planner` | `skill-audit` (Checkpoint 1), `skill-creator`, `skill-edit` | Plane 2 `outputs/<skill-name>/plan.md` or in-session scratch |
| `skill-spec.json` | `skill-planner` or `skill-creator` | `skill-creator`, `skill-edit`, `skill-docs`, `skill-evals`, `skill-audit`, `skill-packager` | Validated against `schemas/skill_spec.schema.json` |
| `audit-report.json` | `skill-audit` | `skill-edit`, `skill-docs`, `skill-packager` | Validated against `schemas/audit_report.schema.json` |
| `eval-report.json` | `skill-evals` | `skill-audit`, `skill-packager` | Validated against `schemas/eval_report.schema.json` |

## 2. Standalone-First Resolution Rule
When any Tier A skill starts:
1. Check if `skill-spec.json` is already active in context or the target workspace.
2. **If present:** Bind to its locked `surface`, `target_agents`, `pattern`, `hub`, `version`, and `author` silently — never re-ask the user questions they already answered.
3. **If absent:** Proceed immediately in **Standalone Mode** — infer facts from the target repo on disk (or ask only the minimal missing intake questions if building from scratch).

## 3. Contradiction Guard
Before any downstream skill writes files:
- Verify `surface: "web"` -> zero `bridge_user_workspace.py`, zero Plane 2 paths, zero `install.sh`.
- Verify `target_agents` subset -> zero unwanted dot-folders (`.github/`, `.cursor/`, `GEMINI.md`, `.claude-plugin/`) outside the selected list.
- Verify `version` -> never bump SemVer (`v1.0.0` default) unless explicitly approved by the user.
- Verify `native_checkers` -> never break existing repo checkers (`<repo>/tools/check_release.py`, `<repo>/engine/doctor.py`, etc.).
