# Decision Log — `skill-evals` (`governance/skill-evals/DECISION-LOG.md`)

- **ADR-001 — Positive + Negative Trigger Separation:** Every `evals/evals.json` requires at least 2 realistic negative trigger cases (`should_trigger: false`) alongside positive cases to verify both precision and recall.
- **ADR-002 — Iterative Description Tuning Loop:** Caps description tuning to 3 focused iterations while enforcing single-line Stage-1 token budgets (`80–450` chars).
