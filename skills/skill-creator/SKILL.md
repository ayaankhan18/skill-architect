---
name: skill-creator
description: "Run structured Two-Layer Pre-Development Intake (dynamic domain questions plus permanent Runtime Surface and Target Coding Agents choices) and scaffold + build a brand-new cross-agent AI Skill repository from scratch with zero unwanted dot-files. Use when creating a brand-new skill repo from an idea or approved plan. Do NOT use for planning architecture first (use skill-planner), upgrading existing skills (use skill-edit), writing standalone READMEs (use skill-docs), running evals (use skill-evals), harsh auditing (use skill-audit), or packaging archives (use skill-packager)."
license: MIT (LICENSE.md)
compatibility: Works with local coding agents (Python 3.9+ standard library) and code-executing web chatbots (Claude.ai via .skill zip upload).
metadata:
  version: "1.0.0"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/skill-architect
---

# skill-creator: Greenfield Skill Intake & Builder

> **Paths:** Every path below (`workflows/`, `references/`, `engine/`, `evals/`) is relative to the folder holding this `SKILL.md`.

## Your Role
You own **Questions + Intake + Greenfield Build**. Given a raw idea (standalone mode) or an approved `plan.md` + `skill-spec.json` from `skill-planner`, you confirm the exact runtime surface and target coding agents, run `engine/scaffold_skill.py`, and author the real working domain workflows, references, and scripts.

## Private Sub-Modules (Load Only What Fits)
| Module | File | Role |
|---|---|---|
| **Intake & Build SOP** | [workflows/create-new-skill.md](workflows/create-new-skill.md) | Step-by-step greenfield build loop |
| **Two-Layer Intake Rules** | [references/intake-qa-principles.md](references/intake-qa-principles.md) | Permanent Surface & Target Agent Qs + 1–2 dynamic domain Qs |
| **Environment-Aware References** | [references/environment-aware-refs.md](references/environment-aware-refs.md) | Local Agent Scan-Then-Confirm Plane 2 vs Web Chatbot Ask-in-Chat |
| **Deterministic Scaffolder** | [engine/scaffold_skill.py](engine/scaffold_skill.py) | Pure-Python generator (`--surface`, `--agents`, `--with-evals`, `--with-ci`) |
| **Trigger & Behavioural Evals** | [evals/evals.json](evals/evals.json) | 6 positive & negative trigger test cases |

## The 4-Step Build Loop
1. **Check Active Spec or Run Two-Layer Intake:** If `skill-spec.json` is already locked by `skill-planner`, skip re-asking answered items. Otherwise read [references/intake-qa-principles.md](references/intake-qa-principles.md) and confirm Surface (`local` / `web` / `both`), Target Agents, and 1–2 dynamic domain choices.
2. **Scaffold Tailored Repository:** Run `python -B engine/scaffold_skill.py --name <skill-name> --surface <local|web|both> --agents <all|subset> [--with-evals] [--with-ci] --out <target-dir>` so **zero unwanted dot-files** are generated.
3. **Author Real Domain Craft:** Replace starter stubs in `skills/<skill-name>/SKILL.md` (<90 lines, single-line `"Use when... Do NOT use..."` description), domain workflows, schemas, and scripts with genuine working logic.
4. **Hand Off or Deliver:** When chained via `skill-interact`, pass the working skill core to `skill-docs`, `skill-evals`, and **Checkpoint 2 (`skill-audit` + crash test)**; when used standalone, verify clean Python AST and present the file map clearly.

## Non-Negotiables
1. **Ask Before Scaffolding:** Never generate `.github/`, `.cursor/`, or `GEMINI.md` unless the user selected those agents (or `all`).
2. **Environment-Aware References:** Local agents scan Plane 2 (`~/Downloads/<Hub Name>/<skill-name>/reference/`) and **always ask confirmation before binding**; Web Chatbots stay pure Ask-in-Chat.
3. **Zero Hardcoded Example Repos:** Use `<skill-name>` and `<your-skill-repo>` placeholders — never hardcode unrelated personal repositories into generated instructions or scripts.
4. **Plain Naming & Version Lock:** Every generated file and folder must have an immediately understandable name, default to `v1.0.0`, and keep zero hidden `.readme/` folders in generated repos.

## Quick Start
```bash
python -B engine/scaffold_skill.py --name <skill-name> --surface both --agents all --with-evals --with-ci --out ../<skill-name>
python -B engine/scaffold_skill.py --name <skill-name> --surface local --agents claude --out ../<skill-name>
python -B engine/scaffold_skill.py --name <skill-name> --surface web --with-evals --out ../<skill-name>
```
