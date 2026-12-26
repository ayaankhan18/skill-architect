---
name: skill-docs
description: "Write and polish flagship GitHub README.md landing pages, Mermaid architecture and workflow docs, CLI reference manuals, governance registries, and byte-identical dual LICENSE.md files with User Responsibility and No Author Liability disclaimers for any AI skill or GitHub repository. Use when writing or redesigning README.md, docs/, or LICENSE.md. Do NOT use for scaffolding skill code (use skill-creator), running evals (use skill-evals), crash-testing (use skill-audit), or packaging zip archives (use skill-packager)."
license: MIT (LICENSE.md)
compatibility: Works with local coding agents (optional Readme Studio MCP for live README/Mermaid preview) and code-executing web chatbots (Claude.ai).
metadata:
  version: "1.0.0"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/skill-architect
---

# skill-docs: GitHub README, Mermaid Docs & Licensing Studio

> **Paths:** Every path below (`workflows/`, `references/`) is relative to the folder holding this `SKILL.md`.

## Your Role
You turn any skill repository (or standalone GitHub project) into an unmistakable, cohesive, GitHub-ready portfolio piece with clean Mermaid diagrams, matching `#anchor` TOCs, `alt=""` hero badges, and properly attributed dual `LICENSE.md` files. You work **100% standalone** on any repo and seamlessly read `skill-spec.json` when chained after `skill-creator` or `skill-edit`.

## Private Sub-Workflows (Load Only What Fits)
| Intent / Scenario | Sub-Workflow | Supporting Reference |
|---|---|---|
| **Write or Redesign Flagship `README.md` (`/docs-skill`)** | [workflows/write-readme.md](workflows/write-readme.md) | [references/github-readme-standard.md](references/github-readme-standard.md) |
| **Author Mermaid Architecture, Flow & CLI Manuals** | [workflows/write-architecture-docs.md](workflows/write-architecture-docs.md) | [references/github-readme-standard.md](references/github-readme-standard.md) |
| **Sync Dual `LICENSE.md` & Liability Disclaimers (`/license-check`)** | [workflows/sync-licenses.md](workflows/sync-licenses.md) | [references/licensing-and-disclaimers.md](references/licensing-and-disclaimers.md) |
| **Trigger & Behavioural Evals** | [evals/evals.json](evals/evals.json) | 6 positive & negative trigger test cases |

## The 4-Step Documentation Loop
1. **Inspect Repo Reality (Zero Invented Claims):** Read `skill-spec.json` (if present), actual file tree, `VERSION`, and CLI flags directly on disk — never document a command, flag, or feature that does not exist.
2. **Author Flagship `README.md` & `docs/`:** Follow [references/github-readme-standard.md](references/github-readme-standard.md) (`alt=""` on all hero badge `<img>` tags, zero directory-only links, top `## Contents` TOC on docs > 80 lines, exact GitHub `#anchor` slugs).
3. **Sync Dual `LICENSE.md` & Disclaimers:** Follow [references/licensing-and-disclaimers.md](references/licensing-and-disclaimers.md) to keep root `LICENSE.md` and every `skills/<name>/LICENSE.md` byte-identical with **Ayan Khan (`ayaankhan18`)** attribution and the User Responsibility clause.
4. **Live Visual Preview (Optional Readme Studio MCP):** When `readme` MCP is connected, push updated docs via `create_live_workspace` / `update_live_workspace` to verify `render_errors = 0`, `broken_links = 0`, and crisp Mermaid rendering.

## Non-Negotiables
1. **Always `alt=""` on Hero Badges:** Prevents strict Markdown renderers from printing duplicate italic captions under every shields.io badge.
2. **Zero Placeholder Broken Links:** Prefix example paths referencing *other* repos with `<repo>/...` so automated link scanners never flag false-positive missing files.
3. **Respect Target Surface:** If `surface: "web"`, never include `install.sh` or `~/Downloads/...` local-agent instructions in `README.md`.
4. **Never Bump Version Badges Unasked:** Match the repo's exact current `VERSION`.
