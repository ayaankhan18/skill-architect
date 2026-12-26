# Workflow: Plan a New Single Skill (`skill-planner/workflows/plan-new-skill.md`)

Use this workflow when designing a single cohesive specialist skill (Pattern A).

## Step 1 — Gather Minimal Planning Inputs
Read what the user already stated; only ask missing items (recommended first, 3–4 quick choices max):
1. **Runtime Surface:** `Both Local Coding Agents & Web Chatbots` / `Local Coding Agents Only` / `Web Chatbots Only`.
2. **Target Coding Agents** *(skip if Web Only)*: Recommend dynamically (`All major agents` for public/general skills, or exact single/subset if named) so only required dot-files are planned.
3. **Core Deliverable & Guardrails:** What concrete artifact the skill outputs, what external tools/MCPs or scripts it needs, and whether starter evals (`--with-evals`) & CI (`--with-ci`) are wanted.

## Step 2 — Author `plan.md` & `skill-spec.json`
Include these exact sections in `plan.md`:
- **Goal & Standalone Value:** One-sentence proof of what the skill delivers cleanly on its own.
- **File Architecture Map:** Exact directory tree showing `skills/<slug>/` (`SKILL.md`, private `workflows/`, `references/`, `engine/`, synced `LICENSE.md`) + only the selected root agent pointers.
- **Mermaid Execution Flow:** Visual flowchart from intake -> build/process -> verification -> delivery.
- **Trigger Boundaries:** Draft single-line YAML `description:` with explicit `"Use when..."` and `"Do NOT use..."` clauses.
- **Verification Plan:** Exact offline commands and live **Readme Studio MCP** check criteria.

Draft matching `skill-spec.json` conforming to `schemas/skill_spec.schema.json`.

## Step 3 — Checkpoint 1: Harsh Plan Audit (1x–2x)
Pass `plan.md` + `skill-spec.json` through `skill-audit`'s `workflows/audit-plan.md`:
- Fix any critical/high findings (unclear filenames, scope bloat, missing surface guards, weak verification).
- Re-run Pass 2 if major changes were made, then present the final plan (and optional live Readme Studio MCP link via `open_markdown_in_readme`) for user approval.
