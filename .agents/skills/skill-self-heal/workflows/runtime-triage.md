# Workflow: Runtime Error Triage (`skill-self-heal/workflows/runtime-triage.md`)

1. **Capture exact failure context:** Script path, command flags, exit code, and stderr line.
2. **Classify failure category:**
   - *Syntax / Import error:* Run Python `ast.parse()` check and verify standard-library-only imports (zero external `pip` dependencies in `skill-architect` engines).
   - *Windows encoding / path error:* Check for missing `sys.stdout.reconfigure(encoding="utf-8", errors="replace")`, raw backslashes passed to `bash`, or hardcoded user directories.
   - *Missing argument / bad target path:* Verify argparse defaults and graceful exit codes (`1` with a clean `[ERROR]` message, never an uncaught stack trace).
   - *Session environment blocker:* If the host terminal working directory is pinned to a renamed/deleted path, state the blocker honestly and provide exact copy-paste verification commands for a fresh terminal.
3. **Apply minimal surgical fix** and re-verify the failing check until `Exit Code 0`.
