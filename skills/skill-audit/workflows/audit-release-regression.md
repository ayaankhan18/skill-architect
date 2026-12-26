# Workflow: Checkpoint 3 — Post-Edit & Release Regression Audit (`skill-audit/workflows/audit-release-regression.md`)

Run after `skill-edit` modifies/upgrades a skill OR before cutting any new version release.

## Mandatory Regression Gates
1. **Native Repo Checkers First:** Re-run every native checker discovered via `audit_skill.py --inspect --target <repo>` (e.g., `<repo>/tools/check_release.py`, `<repo>/engine/doctor.py`) and confirm `Exit Code 0`.
2. **Offline Structural Audit + Adversarial Crash Test:**
   ```bash
   python -B engine/audit_skill.py --target <repo>
   python -B engine/crash_test_skill.py --target <repo>
   ```
3. **Version, Licence & Hygiene Parity:**
   - Run `python -B scripts/self_heal.py` and `python -B scripts/dev_mode.py release-check`.
   - Confirm SemVer matches across every `VERSION`, `SKILL.md`, `.claude-plugin/plugin.json`, and `README.md` badge (no accidental drift or unapproved bumps).
   - Confirm root `LICENSE.md` and every `skills/<name>/LICENSE.md` are byte-identical.
4. **Live Readme Studio MCP Sync Check (When Connected):**
   - Call `get_session_status(session_id)` to verify `open_comments = 0`, `broken_links = 0`, `render_errors = 0`, and check `[HUMAN MESSAGE THREAD]` for any reviewer notes before clearing the repo for `skill-packager`.
