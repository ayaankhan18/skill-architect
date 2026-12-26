# Decision Log — `skill-packager` (`governance/skill-packager/DECISION-LOG.md`)

- **ADR-001 — Dot-File-Safe Full Repo Zip + Portable `.skill` Dual Modes:** Solves Windows Explorer missing dot-folders by preserving `.agents/`, `.claude-plugin/`, `.cursor/`, `.github/`, and `.gitignore` in `repo-zip` mode while keeping `.skill` archives clean for Claude.ai.
- **ADR-002 — Mandatory CRC Integrity Check:** Runs `zipfile.testzip()` on every generated archive before reporting completion.
