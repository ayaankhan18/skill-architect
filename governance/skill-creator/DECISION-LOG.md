# Decision Log — `skill-creator` (`governance/skill-creator/DECISION-LOG.md`)

- **ADR-001 — Distinct Name From Umbrella Repo:** Named `skill-creator` (inside umbrella repo `skill-architect`) to eliminate path/install naming collisions and clarify its greenfield intake + build role.
- **ADR-002 — Two-Layer Pre-Development Intake:** Always confirms Runtime Surface (`local`/`web`/`both`) and exact Target Coding Agents before running `scaffold_skill.py`, preventing unwanted `.github/`, `.cursor/`, or `GEMINI.md` clutter.
