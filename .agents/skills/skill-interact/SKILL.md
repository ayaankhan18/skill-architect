---
name: skill-interact
description: "Central inter-skill communication bus and lifecycle gatekeeper for the skill-architect Two-Tier OS. Coordinates optional skill-spec.json and audit-report.json handoffs across all 7 Tier A skills, enforces standalone-first fallback when any skill is invoked alone, and routes the 3 recurring skill-audit checkpoints (post-plan 1x-2x harsh audit, post-build, post-edit/pre-release). Do NOT use directly for domain authoring or packaging — let Tier A skills execute domain work."
metadata:
  tier: agent-engine
  canonical_dir: .agents/skills/skill-interact/
  version: "1.0.0"
---

# Skill Inter-Skill Communication Bus (`skill-interact`)

`skill-interact` lives strictly inside `.agents/skills/` (Tier B) and coordinates the **7 Tier A user-facing skills** inside `skills/`:
`skill-planner` · `skill-creator` · `skill-edit` · `skill-docs` · `skill-evals` · `skill-audit` · `skill-packager`.

## Core Responsibilities

1. **Standalone-First Fallback (Zero Friction Alone):**
   - If a user invokes **any single Tier A skill directly** (e.g., `skill-docs` on an existing repo, `skill-audit` on a third-party skill, `skill-packager` on any folder) and no `skill-spec.json` exists yet, **never block or force Stage 1 (`skill-planner`)**. Let the invoked skill run cleanly on its own.
2. **Shared Handoff Contract & Contradiction Guard:**
   - Follow [workflows/handoff-protocol.md](workflows/handoff-protocol.md) whenever multiple skills run in sequence.
   - Enforce precedence so downstream skills never contradict locked user choices:
     - `User Explicit Request > skill-spec.json (surface, target_agents, pattern) > Native Repo Checkers > Skill Defaults`
   - Example: if `skill-spec.json` locks `surface: "web"`, neither `skill-creator`, `skill-docs`, nor `skill-packager` may emit `install.sh` or `~/Downloads/...` Plane 2 local instructions.
3. **Recurring `skill-audit` Quality Checkpoints:**
   - Follow [workflows/checkpoint-gates.md](workflows/checkpoint-gates.md) to automatically trigger `skills/skill-audit/SKILL.md` at 3 mandatory lifecycle gates:
     - **Checkpoint 1 — Post-Plan:** 1x harsh plan audit (2x max if critical/high flaws are found) before any code is written.
     - **Checkpoint 2 — Post-Build:** Harsh architecture, file-naming, crash-test & Readme Studio MCP audit after `skill-creator`.
     - **Checkpoint 3 — Post-Edit & Pre-Release:** Regression audit, crash test & native-checker verification after `skill-edit` or before version releases and packaging.
4. **End-to-End Readme Studio MCP Continuity:**
   - Pass the active in-memory `session_id` and `write_token` smoothly across stages (plan -> build/edit -> docs -> evals -> audit -> package) without ever writing hidden session folders inside target skill repositories.

## Internal Workflows
- [workflows/handoff-protocol.md](workflows/handoff-protocol.md) — Optional `skill-spec.json` / `audit-report.json` handoffs & contradiction guard
- [workflows/checkpoint-gates.md](workflows/checkpoint-gates.md) — Recurring `skill-audit` checkpoint rules (Post-Plan 1x–2x, Post-Build, Post-Edit/Pre-Release)
