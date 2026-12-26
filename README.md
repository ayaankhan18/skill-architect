<div align="center">

# Skill Architect (`skill-architect`)

### *The Cross-Agent Two-Tier AI Skill Engineering OS · 7 Standalone Skills + 2 Internal Engine Skills*

**Plan -> Create -> Edit -> Docs -> Evals -> Harsh Audit & Crash Test -> Dot-Safe Package · Dynamic Readme Studio MCP · Pure Python 3.9+**

<p align="center" style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px;"><a href="skills/skill-creator/CHANGELOG.md" style="display:inline-block;"><img src="https://img.shields.io/badge/version-1.0.0-5b46e8?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="LICENSE.md" style="display:inline-block;"><img src="https://img.shields.io/badge/License-MIT-f59e0b?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="#the-7--2-skill-suite" style="display:inline-block;"><img src="https://img.shields.io/badge/Skills-7_Tier_A_%2B_2_Tier_B-059669?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="#production-guardrails" style="display:inline-block;"><img src="https://img.shields.io/badge/Gates-6_Pre--Push_%2B_42_Evals-10b981?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="#cross-agent-architecture" style="display:inline-block;"><img src="https://img.shields.io/badge/Works_With-Antigravity_%7C_Claude_Code_%26_.ai_%7C_Cursor_%7C_Codex-0f172a?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="docs/mcp_setup.md" style="display:inline-block;"><img src="https://img.shields.io/badge/MCP-Readme_Studio_%28Free%29-7c3aed?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="#quick-start-60-seconds" style="display:inline-block;"><img src="https://img.shields.io/badge/Engine-Pure_Python_3.9%2B-2563eb?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a></p>

<p align="center"><a href="#quick-start-60-seconds">Quick Start</a> · <a href="#the-7--2-skill-suite">The 7 + 2 Suite</a> · <a href="#cross-agent-architecture">Cross-Agent Boot</a> · <a href="#production-guardrails">Guardrails</a> · <a href="#file-architecture-map">File Map</a> · <a href="#documentation-and-manuals">Manuals &amp; CLI</a> · <a href="#workspace-hygiene-and-git-ready-reset">Git-Ready Reset</a></p>

</div>

---

> [!TIP]
> **Standalone-First + Connected Together — Powered by [Readme Studio](https://readme.scribenovo.com) MCP + Pure Python:**  
> Install **all 7 skills together** for a complete end-to-end engineering pipeline (**Plan -> 1x–2x Harsh Plan Audit -> Intake & Create -> Surgical Edit -> Flagship Docs -> Trigger Evals -> Crash Test & Audit -> Dot-Safe Packaging**), OR install **any single skill standalone** (`bash install.sh claude --only <skill-name>` or upload one `.skill` zip to Claude.ai) — every Tier A skill delivers a complete, valuable result on its own.

**Skill Architect (`skill-architect`)** turns **Local Coding Agents** (**Antigravity, Claude Code, Cursor, OpenAI Codex, Gemini CLI, GitHub Copilot**) and **Web Chatbots with Code Execution** (**Claude.ai** via `.skill` zip upload) into a disciplined, multi-skill engineering studio with zero external Python dependencies.

## Contents

- [Cross-Agent Architecture](#cross-agent-architecture)
- [The 7 + 2 Skill Suite](#the-7--2-skill-suite)
- [Quick Start (60 Seconds)](#quick-start-60-seconds)
- [Production Guardrails](#production-guardrails)
- [File Architecture Map](#file-architecture-map)
- [Workspace Hygiene and Git-Ready Reset](#workspace-hygiene-and-git-ready-reset)
- [Documentation and Manuals](#documentation-and-manuals)
- [License](#license)

---

## Cross-Agent Architecture

Strict **Two-Tier Skill Boundary** bridged by [.agents/skills.json](.agents/skills.json) with zero duplicated rules across root pointers:

```mermaid
flowchart LR
  subgraph Entry["Thin Root Entry Pointers"]
    AG["AGENTS.md · CLAUDE.md · GEMINI.md\nSKILL.md · .cursor/ · .github/"]
  end

  subgraph Core["Single Source of Truth"]
    RT["ROUTING.md\nMaster Switchboard"]
    RL[".agents/rules/AGENTS.md\nTwo-Tier & Checkpoint Rules"]
  end

  subgraph TierA["Tier A: 7 Standalone Skills (skills/)"]
    S1["skill-planner -> skill-creator -> skill-edit\nskill-docs -> skill-evals -> skill-audit -> skill-packager"]
  end

  subgraph TierB["Tier B: 2 Engine Skills (.agents/skills/) + MCP"]
    B1["skill-interact · skill-self-heal"]
    RM["Readme Studio MCP (Dynamic, Plan -> Package)"]
  end

  AG --> RT & RL --> S1
  B1 -. "Handoffs & 3 Audit Checkpoints" .-> S1
  S1 --> RM
```

| Root Entry File | Auto-Loaded By | Canonical Target |
|---|---|---|
| [SKILL.md](SKILL.md) | Workspace bootstrap & single-folder loaders | [ROUTING.md](ROUTING.md) & [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) |
| [AGENTS.md](AGENTS.md) | Antigravity, Cursor, OpenAI Codex, Windsurf, OpenCode, Cline, Roo | [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) |
| [CLAUDE.md](CLAUDE.md) · [GEMINI.md](GEMINI.md) | Claude Code · Gemini CLI | [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) |
| [.cursor/rules/skill-architect.mdc](.cursor/rules/skill-architect.mdc) · [.github/copilot-instructions.md](.github/copilot-instructions.md) | Cursor Rules · GitHub Copilot | [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) |
| Any `skills/<skill-name>/` *(packaged via `package_skill.py`)* | **Claude.ai** (Settings > Capabilities > Skills) & code-executing Web Chatbots | Standalone Ask-in-Chat execution |

---

## The 7 + 2 Skill Suite

### Tier A — 7 Standalone-First User-Facing Skills (`skills/` ONLY)

| # | Skill | Standalone Outcome | Engine / Key Reference |
|---:|---|---|---|
| **1** | **[`skill-planner`](skills/skill-planner/SKILL.md)** (`/plan-skill`) | Designs `plan.md` + `skill-spec.json` (single skill, Two-Tier OS, or upgrade), triggers Checkpoint 1 harsh plan audit (1x–2x) & optional live Readme Studio plan preview | [architecture-patterns.md](skills/skill-planner/references/architecture-patterns.md) · [readme-studio-mcp.md](skills/skill-planner/references/readme-studio-mcp.md) |
| **2** | **[`skill-creator`](skills/skill-creator/SKILL.md)** (`/new-skill`) | Runs Two-Layer Intake (`local`/`web`/`both` + exact target agents) and scaffolds + builds a brand-new skill repo with zero unwanted dot-files | [scaffold_skill.py](skills/skill-creator/engine/scaffold_skill.py) · [intake-qa-principles.md](skills/skill-creator/references/intake-qa-principles.md) |
| **3** | **[`skill-edit`](skills/skill-edit/SKILL.md)** (`/edit-skill`) | Surgically upgrades existing skill folders (`--inspect`), splits monoliths, and ships feature edits while preserving native checkers | [upgrade-existing-skill.md](skills/skill-edit/workflows/upgrade-existing-skill.md) · [native-checker-preservation.md](skills/skill-edit/references/native-checker-preservation.md) |
| **4** | **[`skill-docs`](skills/skill-docs/SKILL.md)** (`/docs-skill`) | Writes flagship GitHub `README.md` (`alt=""` badges), Mermaid `docs/`, and byte-identical dual `LICENSE.md` with liability disclaimers on any repo | [github-readme-standard.md](skills/skill-docs/references/github-readme-standard.md) · [licensing-and-disclaimers.md](skills/skill-docs/references/licensing-and-disclaimers.md) |
| **5** | **[`skill-evals`](skills/skill-evals/SKILL.md)** (`/eval-skill`) | Authors positive/negative trigger evals (`evals.json`), grades rubrics, and iteratively tunes YAML `description:` boundaries | [run_evals.py](skills/skill-evals/engine/run_evals.py) · [optimize-description.md](skills/skill-evals/workflows/optimize-description.md) |
| **6** | **[`skill-audit`](skills/skill-audit/SKILL.md)** (`/audit-skill`) | Runs 3-checkpoint harsh audits (Post-Plan 1x–2x, Post-Build, Post-Edit/Release), adversarial crash tests, naming/architecture checks & dynamic Readme Studio MCP review | [audit_skill.py](skills/skill-audit/engine/audit_skill.py) · [crash_test_skill.py](skills/skill-audit/engine/crash_test_skill.py) |
| **7** | **[`skill-packager`](skills/skill-packager/SKILL.md)** (`/package-skill`) | Runs cleanup + release gates and builds CRC-verified Claude.ai `.skill` and dot-file-safe full repo `.zip` archives | [package_skill.py](skills/skill-packager/engine/package_skill.py) · [prepare-release.md](skills/skill-packager/workflows/prepare-release.md) |

### Tier B — 2 Internal Agent Engine Skills (`.agents/skills/` ONLY)

- **[`skill-interact`](.agents/skills/skill-interact/SKILL.md):** Shares optional `skill-spec.json` / `audit-report.json` handoffs, enforces standalone-first fallback, and routes all 3 recurring `skill-audit` checkpoints.
- **[`skill-self-heal`](.agents/skills/skill-self-heal/SKILL.md):** Zero-deflection runtime triage, Two-Tier boundary guard, Windows UTF-8/path patching, and invariant auto-repair.

---

## Quick Start (60 Seconds)

### 1. Install All 7 Skills (or Just 1 Standalone Skill)
```bash
git clone https://github.com/ayaankhan18/skill-architect.git
cd skill-architect

bash install.sh                               # all 7 Tier A skills -> ~/.agents/skills
bash install.sh claude                        # all 7 Tier A skills -> ~/.claude/skills
bash install.sh antigravity                   # all 7 Tier A skills -> ~/.gemini/config/skills
bash install.sh claude --only <skill-name>    # install just 1 standalone skill (e.g. skill-audit)
bash install.sh --all --link                  # symlink across every coding agent
```
*Claude Code Plugin Marketplace:* `/plugin marketplace add ayaankhan18/skill-architect` -> `/plugin install skill-architect@skill-architect-marketplace`

### 2. Verify Self-Health & Audit Any Target Skill Repository
*(Replace `<path-to-your-skill>` with any local skill repository path.)*
```bash
python -B scripts/dev_mode.py release-check
python -B skills/skill-audit/engine/audit_skill.py --target <path-to-your-skill>
python -B skills/skill-audit/engine/crash_test_skill.py --target <path-to-your-skill>
```

### 3. Create a Tailored Skill & Package Dot-File-Safe Archives
*(Replace `<skill-name>` with your desired kebab-case skill name.)*
```bash
# Scaffold a Claude-only local skill (zero unwanted .cursor/, .github/, or GEMINI.md)
python -B skills/skill-creator/engine/scaffold_skill.py \
  --name <skill-name> --surface local --agents claude --with-evals --out ../<skill-name>

# Package verified Claude.ai .skill + dot-file-safe full repo .zip (CRC checked)
python -B skills/skill-packager/engine/package_skill.py --target . --mode both --out ../
```

---

## Production Guardrails

| Guardrail | What It Guarantees |
|---|---|
| **1-Skill Standalone Test** | Every Tier A skill produces a complete, useful deliverable alone and connects silently via `skill-interact` when installed together. |
| **3 Recurring `skill-audit` Checkpoints** | Harsh Plan Audit (1x–2x before coding), Post-Build Audit + Crash Test, and Post-Edit / Pre-Release Regression Gate. |
| **Zero Unwanted Dot-File Clutter** | Permanent Runtime Surface (`local`/`web`/`both`) & Target Agents intake emits only the entry files requested by the user. |
| **End-to-End Dynamic Readme Studio MCP** | Used from Stage 1 (`skill-planner`) through Stage 7 (`skill-packager`), loads `readme://skills/readme-collab`, polls `[HUMAN MESSAGE THREAD]`, offers setup via [docs/mcp_setup.md](docs/mcp_setup.md), and creates zero hidden `.readme/` repo folders. |
| **42 Built-In Evals & Crash Testing** | Every Tier A skill ships its own positive/negative `evals/evals.json` suite verified by `run_evals.py`; `crash_test_skill.py` catches unhandled CLI tracebacks; GitHub Actions runs all 6 gates on every push/PR. |
| **Zero Hardcoded Repos & Synced Licensing** | Uses generic `<skill-name>` / `<path-to-your-skill>` placeholders everywhere; keeps root `LICENSE.md` and all 7 `skills/<name>/LICENSE.md` byte-identical with the **Ayan Khan** User Responsibility clause; SemVer (`v1.0.0`) never bumps unasked. |

---

## File Architecture Map

```text
skill-architect/
├── SKILL.md · AGENTS.md · CLAUDE.md · GEMINI.md   # Thin cross-agent auto-boot pointers
├── ROUTING.md · commands/COMMANDS.md              # Master switchboard & slash-command catalog
├── install.sh · LICENSE.md · .gitignore           # Global/standalone installer, MIT + disclaimer & hygiene
├── .github/workflows/release-check.yml            # Automated 6-gate GitHub Actions CI
├── .agents/
│   ├── skills.json · rules/AGENTS.md              # Two-Tier bridge & canonical operating rules
│   └── skills/                                    # Tier B (2): skill-interact, skill-self-heal
├── skills/                                        # Tier A (7): skill-planner, skill-creator, skill-edit,
│                                                  #             skill-docs, skill-evals, skill-audit, skill-packager
├── schemas/ · governance/ · docs/                 # JSON schemas, centralized 7-skill governance, Mermaid & MCP guides
├── scripts/                                       # bridge_user_workspace, self_heal, cleanup_workspace, dev_mode
└── temp/scratch/                                  # 1-click purgeable scratch folder
```

---

## Workspace Hygiene and Git-Ready Reset

```bash
python -B scripts/cleanup_workspace.py --all --dry-run
python -B scripts/cleanup_workspace.py --git-ready
python -B scripts/dev_mode.py release-check
```

---

## Documentation and Manuals

- **[Complete System Architecture & File Map (`docs/architecture.md`)](docs/architecture.md)** — Two-Tier OS diagram, full file map & 9-script tooling matrix
- **[Operational Flows (`docs/flow.md`)](docs/flow.md)** — Mermaid flows for the 7-skill lifecycle, 3 checkpoints & 6-gate release pipeline
- **[CLI Reference Manual (`docs/cli_reference.md`)](docs/cli_reference.md)** — Complete flags for all 5 Tier A engines & root OS scripts
- **[Readme Studio MCP Setup Guide (`docs/mcp_setup.md`)](docs/mcp_setup.md)** — Copy-paste Remote MCP setup for Antigravity, Claude Code, Cursor, Codex & Windsurf
- **[Master Command Catalog (`commands/COMMANDS.md`)](commands/COMMANDS.md)** — Slash commands and natural-language triggers
- **[Developer & Maintainer Guide (`docs/developer_guide.md`)](docs/developer_guide.md)** — Two-Tier modularization rules & 6-gate checklist
- **[Centralized Governance Registry (`governance/README.md`)](governance/README.md)** — Suite & per-skill ADRs, operating states & manifests

---

## License

Copyright (c) 2026 **Ayan Khan** (`ayaankhan18`).

- **Original Code, Blueprints & Documentation:** Licensed under the **MIT License** — see [LICENSE.md](LICENSE.md).
- **User Responsibility Disclaimer:** Users are solely responsible for verifying the licensing and legality of any code, fonts, images, datasets, models, or third-party assets they add to or publish with skills created using `skill-architect`; the author (**Ayan Khan**) is not liable for unauthorized or copyrighted material used by end users (see [LICENSE.md](LICENSE.md)).
