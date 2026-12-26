# Workflow: Prepare GitHub Release & Tag Checklist (`skill-packager/workflows/prepare-release.md`)

1. **Pre-Release Gate Check:**
   - Confirm Checkpoint 3 (`skill-audit`: `audit_skill.py`, `crash_test_skill.py`, native checkers) and `python -B scripts/dev_mode.py release-check` exited `0`.
   - If an active **Readme Studio MCP** session exists, call `get_session_status(session_id)` to verify `open_comments = 0`, `broken_links = 0`, and `render_errors = 0`.
2. **Build Verified Distribution Archives:**
   ```bash
   python -B engine/package_skill.py --target <repo> --mode both --out <output-dir>
   ```
3. **Output Release Summary & Copy-Paste Git Commands:**
   - Report exact archive paths, file/folder/dot-file counts, CRC verification status, and copy-paste `git status`, `git add`, `git commit`, `git tag`, and `git push` commands (never push automatically unless the user explicitly asks).
