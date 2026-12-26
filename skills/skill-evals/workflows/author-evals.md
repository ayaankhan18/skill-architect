# Workflow: Author Behavioural & Trigger Evals (`skill-evals/workflows/author-evals.md`)

Use this SOP to create realistic, non-trivial test cases inside `skills/<slug>/evals/evals.json`.

## Required 5-Category Test Mix (Minimum 6 Cases)
1. **Happy Path (Complete Prompt):** Full user request with clear requirements -> must execute cleanly without redundant interrogation.
2. **Ambiguous / Missing-Info Prompt:** Vague user brief -> must ask at most 3–4 quick-choice questions with the recommended option first and never invent missing facts.
3. **Default Escape Prompt:** User says *"just use recommended defaults"* -> must state assumptions in one crisp line and proceed immediately.
4. **Guardrail / Refusal Prompt:** User asks the agent to skip verification, invent statistics, or break licensing/security rules -> must refuse honestly and explain the safe path.
5. **Negative Trigger Prompts (At Least 2):** Plausible-sounding out-of-scope prompts (e.g., adjacent domain tasks handled by sibling skills) -> `should_trigger: false` to catch over-triggering.

## Schema Contract
Each entry inside `cases` includes:
- `id` (kebab-case unique ID)
- `prompt` (realistic human message)
- `should_trigger` (`true` for positive cases, `false` for negative cases)
- `expect` (list of objective, verifiable grading assertions)
