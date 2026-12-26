# Workflow: File Naming & Modular Architecture Audit (`skill-audit/workflows/audit-naming-and-architecture.md`)

Enforces clean, expert-level modularization and human-understandable file naming across any skill repo:

1. **Plain, Self-Explanatory Filenames:**
   - Reject cryptic abbreviations or internal metaphor names (e.g., `*-hand.md`, `*-brain.md`, `misc.md`, `stuff.py`).
   - Prefer exact functional names: `readme-studio-mcp.md`, `crash_test_skill.py`, `package_skill.py`, `intake-qa-principles.md`.
2. **Strict Progressive Disclosure & Modularity:**
   - Every `SKILL.md` acts as a lean router (`<= 120` lines, `<= 2,500` tokens) linking private `workflows/`, `references/` (or `blueprints/`), and `engine/` sub-modules.
   - Zero duplicated canonical rules inside root pointers (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/`, `.github/`).
3. **Two-Tier Boundary Check (For Pattern B Multi-Skill Suites):**
   - Confirm `.agents/skills.json` bridges `skills/` (Tier A user-facing) and `.agents/skills/` (Tier B internal engine only).
   - Confirm zero cross-tier copies and zero unlinked Markdown orphans.
4. **Routing Completeness:**
   - Confirm every Tier A skill and every key script is reachable from `ROUTING.md`, `commands/COMMANDS.md`, `governance/README.md`, and `README.md` with exact file links (zero directory-only links).
