# Reference: Native Checker Preservation (`skill-edit/references/native-checker-preservation.md`)

Existing mature skills often ship their own strict release checkers (e.g., `<repo>/tools/check_release.py`, `<repo>/engine/doctor.py`, `<repo>/evals/run_acceptance.sh`). Breaking them breaks the user's trust.

## Mandatory Pre-Edit Checklist
1. **Locate all native checkers** via `audit_skill.py --inspect --target <repo>` before touching files.
2. **Read every checker line-by-line** and list its hard assertions:
   - Exact `README.md` section headings or tree regexes (e.g., `## Project structure` followed by a `text` code fence).
   - Exact licence parity checks across root `LICENSE.md` and skill-inner `LICENSE.md`.
   - Allowed YAML frontmatter fields or character-length caps.
   - Cross-platform shell checks (if a native checker calls `bash -n` on Windows with raw absolute paths, fix it to pass POSIX relative paths with `cwd=ROOT`).
3. **Wire, never replace:** Call native checkers directly inside `scripts/dev_mode.py release-check` as an explicit gate so both OS checks and native checks must pass together.
