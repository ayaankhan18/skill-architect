# Workflow: Refactor a Monolith Skill (`skill-edit/workflows/refactor-monolith.md`)

Use this SOP when an existing `SKILL.md` exceeds ~120 lines or ~2,500 tokens (causing Lost-in-the-Middle degradation or slow Stage-2 context loads).

## Step 1 — Map Logical Sub-Modules
1. If **Readme Studio MCP** is connected, publish the skill (`create_live_workspace(..., open_view: "routing")`) and run `analyze_skill_workspace` (plus guide the user to **Skill Doctor** / **Agent POV** attention heatmap for split diagnostics).
2. Group monolithic instructions into clean, plainly named private sub-files:
   - `workflows/<task-name>.md` — Step-by-step procedural SOPs.
   - `references/<topic-name>.md` — Static standards, rubrics, schemas, and playbooks.
   - `engine/<script-name>.py` — Deterministic logic that should be code instead of prose.

## Step 2 — Shrink `SKILL.md` Into a Lean Router (<90 Lines)
1. Keep YAML frontmatter crisp with single-line `"Use when... Do NOT use..."` boundaries.
2. Replace inline walls of text with a compact routing table pointing to each private `workflows/` and `references/` file.
3. Verify every extracted file is explicitly linked from `SKILL.md` so **0 unlinked orphans** and **0 broken `#anchors`** exist.

## Step 3 — Checkpoint 3 Verification
Run `skill-audit` (`audit_skill.py` + `crash_test_skill.py` + live Readme Studio MCP update) to confirm Stage-2 token reduction and `0` regressions.
