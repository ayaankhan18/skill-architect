# Workflow: Run Trigger & Rubric Benchmarks (`skill-evals/workflows/run-trigger-evals.md`)

1. **Run Deterministic Offline Scoring First:**
   ```bash
   python -B engine/run_evals.py --target <repo>
   ```
   Verifies JSON validity, required fields (`id`, `prompt`, `expect`), negative trigger coverage, and lexical trigger separation against every `SKILL.md` `description:` in the repo.
2. **Cross-Skill Collision Check (Readme Studio MCP):**
   - If `readme` MCP is connected, load `readme://skills/readme-collab` and inspect available collision/runtime tools (e.g., `run_collision_and_clash_audit`) to catch pairwise overlap across multi-skill repos.
3. **With-Skill vs. Without-Skill Rubric Grading:**
   - For each behavioural case in `evals.json`, evaluate outputs objectively against every bullet in `expect` (`PASS` / `FAIL` with concrete evidence).
   - Never grade an unrun test as `PASS`; output an honest `eval-report.json` conforming to `schemas/eval_report.schema.json`.
