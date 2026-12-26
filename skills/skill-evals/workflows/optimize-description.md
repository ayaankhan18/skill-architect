# Workflow: Optimize YAML `description:` Trigger Boundaries (`skill-evals/workflows/optimize-description.md`)

Use this SOP whenever `run_evals.py` or live testing reports missed triggers (low recall) or false activations (low precision).

## Tuning Rules (Max 3 Iterations)
1. **Fix Under-Triggering (Low Recall):** Add the exact natural-language verbs and task nouns real users type inside `"Use when ..."` — avoid vague marketing adjectives.
2. **Fix Over-Triggering (Low Precision):** Add an explicit `"Do NOT use for ... (use <sibling-skill>)."` boundary naming adjacent out-of-scope intents.
3. **Respect Stage-1 Token Budget:** Keep the single-line quoted `description:` between `80` and `450` characters (under ~110 tokens per skill) so Stage-1 system prompts stay fast and lean.
4. **Re-Verify After Every Edit:** Re-run `python -B engine/run_evals.py --target <repo>` and confirm precision & recall improve without breaking sibling skills.
