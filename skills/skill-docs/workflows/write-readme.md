# Workflow: Write or Redesign Flagship `README.md` (`skill-docs/workflows/write-readme.md`)

1. **Audit Repo Reality First:** Read `VERSION`, `SKILL.md` files, `scripts/`, `install.sh`, and any native README assertions (e.g., `## Project structure` if required by `<repo>/tools/check_release.py`).
2. **Apply Exact Hero & 9-Section Cadence:** Follow [../references/github-readme-standard.md](../references/github-readme-standard.md):
   - Centered `<div align="center">` hero with up to 7 color-matched `for-the-badge` pills, **every badge `<img>` carrying `alt=""`**.
   - Single-row quick-jump anchor bar matching exact `##` heading slugs.
   - `> [!TIP]` summary + bold intro paragraph covering exact target surface(s) (`local` / `web` / `both`) + `## Contents` TOC.
   - Mermaid `flowchart LR` architecture diagram + Root Entry File table (only listing entry files that actually exist in the repo!).
   - Numbered Capabilities table (every link pointing to a concrete file, zero directory-only links).
   - 60-Second Quick Start, Production Guardrails table, File Architecture Map, Workspace Hygiene, Documentation index, and License + User Responsibility summary.
3. **Verify Links & Preview:** Confirm every internal `#anchor` matches its heading slug and preview in **Readme Studio MCP** (if connected) to verify `render_errors = 0`.
