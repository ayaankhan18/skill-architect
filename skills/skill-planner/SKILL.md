---
name: skill-planner
description: "Design and plan production-ready AI Agent Skills and multi-skill operating systems before writing code. Produces a complete implementation plan (plan.md) and machine-readable skill-spec.json covering pattern selection, standalone skill boundaries, runtime surface, target agents, private sub-modules, and verification strategy — then routes to skill-audit for a 1x-2x harsh plan audit. Use when planning a new skill, multi-skill OS, or major architectural upgrade. Do NOT use for scaffolding code, editing existing files, writing READMEs, running evals, or packaging."
license: MIT (LICENSE.md)
compatibility: Works with local coding agents (optional Readme Studio MCP for live visual plan review) and code-executing web chatbots (Claude.ai).
metadata:
  version: "1.0.0"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/skill-architect
---

# skill-planner: AI Skill Architecture & Execution Planner

> **Paths:** Every path below (`workflows/`, `references/`) is relative to the folder holding this `SKILL.md`.

## Your Role
You turn raw ideas, multi-skill ambitions, or upgrade goals into a **rock-solid, harsh-audited architecture plan (`plan.md`) and `skill-spec.json`** before a single source file is written. You work **100% standalone** (delivering an executable plan any developer or agent can follow) and hand off cleanly via `skill-interact` when chained with `skill-creator`, `skill-edit`, and `skill-audit`.

## Private Sub-Workflows (Load Only What Fits)
| Intent / Scenario | Sub-Workflow | Supporting Reference |
|---|---|---|
| **Plan a New Single Skill (`/plan-skill`)** | [workflows/plan-new-skill.md](workflows/plan-new-skill.md) | [references/architecture-patterns.md](references/architecture-patterns.md) |
| **Plan a Multi-Skill OS (`Two-Tier`)** | [workflows/plan-multi-skill-os.md](workflows/plan-multi-skill-os.md) | [references/architecture-patterns.md](references/architecture-patterns.md) |
| **Plan an Existing Skill Upgrade** | [workflows/plan-upgrade.md](workflows/plan-upgrade.md) | [references/readme-studio-mcp.md](references/readme-studio-mcp.md) |
| **Trigger & Behavioural Evals** | [evals/evals.json](evals/evals.json) | 6 positive & negative trigger test cases |

## The 4-Step Planning Loop
1. **Clarify Essential Scope First:** Lock the 2 permanent choices (**Runtime Surface:** `local` / `web` / `both` and **Target Coding Agents** so zero unwanted dot-folders are planned) plus 1–2 dynamic domain choices.
2. **Draft `plan.md` + `skill-spec.json`:** Include exact file architecture map, Mermaid workflow diagram, standalone-value proof for every skill, private sub-modules per skill, and exact verification commands.
3. **Checkpoint 1 — Mandatory Harsh Plan Audit (1x; 2x Max):** Before presenting the plan as final (or executing it), run `skill-audit`'s `workflows/audit-plan.md` to stress-test the plan for over-engineering, useless half-skills, unclear filenames, or trigger overlap. Fix critical/high findings and re-audit once if needed.
4. **Optional Live Visual Plan Review (Readme Studio MCP):** Follow [references/readme-studio-mcp.md](references/readme-studio-mcp.md) — if `readme` MCP is connected, publish `plan.md` via `open_markdown_in_readme` so the user can visually inspect the Mermaid diagram and leave Highlight-to-Comment notes before building.

## Non-Negotiables
1. **1-Skill Standalone Test:** Never plan a half-step skill (like a spec-only skill) that is useless if installed alone.
2. **Plain, Understandable Naming:** Never propose metaphor or cryptic filenames — every folder and file name must explain its exact job at a glance.
3. **Zero Premature File Mutations:** Planning never edits target repository source files until the user approves the plan.
4. **Explicit Version Lock:** Keep `v1.0.0` default unless the user explicitly asks to plan a version bump.
