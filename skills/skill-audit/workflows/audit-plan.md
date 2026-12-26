# Workflow: Checkpoint 1 — Harsh Plan Audit (1x–2x) (`skill-audit/workflows/audit-plan.md`)

Run this ruthless pre-build audit immediately after `skill-planner` produces `plan.md` + `skill-spec.json` — BEFORE any code or folders are created.

## Pass 1 — Harsh Plan Interrogation
Score the plan against [../references/harsh-audit-rubric.md](../references/harsh-audit-rubric.md):
1. **1-Skill Standalone Test:** Does EVERY planned Tier A skill deliver a complete, useful result if installed completely alone? Reject any "half-step" skill (e.g., an intake-only or spec-only skill).
2. **File Naming & Modularity Check:** Are all planned folder and file names plain, self-explanatory, and free of internal metaphor jargon? Is every skill's private sub-module kept strictly inside its own folder?
3. **Trigger Overlap & Scope Creep Check:** Do all planned `SKILL.md` descriptions have distinct `"Use when..."` AND `"Do NOT use..."` boundaries? Does the plan exclude features the user explicitly rejected?
4. **Surface & Agent Hygiene Check:** If `surface: "web"`, does the plan omit Plane 2 local folders and `install.sh`? If specific agents are selected, does it omit all unselected dot-folders?
5. **Verification Realism Check:** Does the plan include concrete, runnable automated tests + live **Readme Studio MCP** checks (without hidden `.readme/` repo litter)?

## Pass 2 — Loop Rule (Max 2 Passes)
- If Pass 1 reports **0 `CRITICAL` and 0 `HIGH`** findings -> approve plan (`PASS`) and proceed.
- If Pass 1 finds any **`CRITICAL` or `HIGH`** flaw -> send exact itemized fixes back to `skill-planner`, revise `plan.md`, and run **Pass 2** to verify every flaw is eliminated before building.
