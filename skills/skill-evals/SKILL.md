---
name: skill-evals
description: "Author, execute, and grade behavioural evaluations and positive/negative trigger benchmarks for any AI Agent Skill, and iteratively optimize SKILL.md YAML descriptions to maximize trigger precision and recall. Use when testing whether a skill triggers accurately, grading output quality against rubrics, or tuning a skill description. Do NOT use for scaffolding new repos (use skill-creator), writing READMEs (use skill-docs), structural crash-testing (use skill-audit), or packaging archives (use skill-packager)."
license: MIT (LICENSE.md)
compatibility: Works with local coding agents (Python 3.9+ standard library; optional Readme Studio MCP for collision & Trace X-Ray checks) and code-executing web chatbots (Claude.ai).
metadata:
  version: "1.0.0"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/skill-architect
---

# skill-evals: Behavioural Evals & Trigger Description Optimizer

> **Paths:** Every path below (`workflows/`, `engine/`) is relative to the folder holding this `SKILL.md`.

## Your Role
You verify that an AI Agent Skill **triggers when it should, stays silent when it shouldn't, and consistently passes real-world task rubrics**. You work **100% standalone** on any skill repository and read `skill-spec.json` seamlessly when chained inside the `skill-architect` OS.

## Private Sub-Modules (Load Only What Fits)
| Intent / Scenario | Sub-Workflow / Tool | Role |
|---|---|---|
| **Author Eval Suite (`<repo>/evals/evals.json`)** | [workflows/author-evals.md](workflows/author-evals.md) | Write happy-path, missing-info, guardrail & negative trigger cases |
| **Run Trigger & Rubric Benchmarks (`/eval-skill`)** | [workflows/run-trigger-evals.md](workflows/run-trigger-evals.md) | Score positive/negative trigger precision, recall & output pass rates |
| **Optimize YAML `description:` Loop** | [workflows/optimize-description.md](workflows/optimize-description.md) | Iteratively sharpen trigger phrasing & `"Do NOT use..."` boundaries |
| **Deterministic Eval Validator** | [engine/run_evals.py](engine/run_evals.py) | Pure-Python JSON/schema validator & lexical trigger precision/recall scorer |
| **Trigger & Behavioural Evals** | [evals/evals.json](evals/evals.json) | 6 positive & negative trigger test cases |

## The 4-Step Evaluation Loop
1. **Inspect Existing Evals or Author Starter Cases:** Check `<repo>/skills/<slug>/evals/evals.json`. If missing, follow [workflows/author-evals.md](workflows/author-evals.md) to build realistic positive + negative trigger cases.
2. **Run Deterministic Validation & Trigger Scoring:** Execute `python -B engine/run_evals.py --target <repo>` (and if **Readme Studio MCP** is connected, invoke `run_collision_and_clash_audit` or Trace X-Ray when available).
3. **Run Behavioural Comparison & Tune `description:`:** Follow [workflows/run-trigger-evals.md](workflows/run-trigger-evals.md) and [workflows/optimize-description.md](workflows/optimize-description.md) to compare with-skill vs. without-skill quality and refine any under-triggering or over-triggering `SKILL.md` description.
4. **Emit Honest `eval-report.json`:** Report exact pass/fail counts, precision, recall, and unresolved edge cases without inventing numbers.

## Quick Start
```bash
python -B engine/run_evals.py --target <repo>
python -B engine/run_evals.py --target <repo> --json
```
