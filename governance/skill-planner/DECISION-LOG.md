# Decision Log — `skill-planner` (`governance/skill-planner/DECISION-LOG.md`)

- **ADR-001 — Mandatory Checkpoint 1 Plan Audit:** Every generated `plan.md` + `skill-spec.json` is routed through `skill-audit` (`audit-plan.md`, 1x–2x max) before coding starts to eliminate half-step skills, trigger overlap, and unclear filenames early.
- **ADR-002 — Early Readme Studio MCP Review:** Supports publishing `plan.md` via `open_markdown_in_readme` so human reviewers can visually inspect Mermaid diagrams before any source files are created.
