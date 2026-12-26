# Workflow: Checkpoint 2 — Repo Audit & Crash Test (`skill-audit/workflows/audit-repo-and-crash-test.md`)

Run after `skill-creator` builds a new skill (or standalone on any skill repository).

## Step 1 — Tier 1 Live Audit via Readme Studio MCP
Follow [../references/readme-studio-mcp.md](../references/readme-studio-mcp.md):
- If `readme` MCP is connected: upload the workspace cleanly (single `create_live_workspace` call for repos < 1 MB; `manage_workspace_upload` for larger repos), run `analyze_skill_workspace` + `get_workspace_brief`, and check for `0` missing refs, `0` broken links, `0` unlinked orphans, `0` render errors, and lean Stage-2 token budgets.
- If not connected: proactively offer to help connect it and proceed immediately to Step 2.

## Step 2 — Tier 2 Deterministic Audit & Adversarial Crash Test
```bash
python -B engine/audit_skill.py --target <repo>
python -B engine/crash_test_skill.py --target <repo>
```
Verify:
- `audit_skill.py`: `0` errors (`#anchors`, links, orphans, YAML, Two-Tier boundary, naming clarity, Multi-OS portability, AST, JSON, `.gitignore`).
- `crash_test_skill.py`: Every Python CLI script passes `--help`, handles missing/invalid arguments gracefully (zero uncaught Python tracebacks!), rejects nonexistent target paths cleanly, and passes cross-OS encoding/path guards.

## Step 3 — Emit `audit-report.json` & Route Fixes
If any `CRITICAL` or `HIGH` failure exists, route exact fixes back to `skill-edit` or `skill-docs` and re-run before allowing `skill-packager` to package.
