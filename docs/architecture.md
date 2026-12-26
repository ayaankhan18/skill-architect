# 🏛️ skill-architect — System Architecture & File Map (`docs/architecture.md`)

Complete technical architecture, **Two-Tier Multi-Skill OS (`7 Tier A + 2 Tier B`)** boundary, end-to-end **Readme Studio MCP** integration, visual file map, and deterministic engine matrix for **`skill-architect`**.

## Contents

- [1. Two-Tier Multi-Skill OS Architecture](#1-two-tier-multi-skill-os-architecture)
- [2. End-to-End Readme Studio MCP Integration](#2-end-to-end-readme-studio-mcp-integration)
- [3. Complete File Architecture Map (What Every Folder Does)](#3-complete-file-architecture-map-what-every-folder-does)
- [4. Standalone-First Plus Connected Handoff Model](#4-standalone-first-plus-connected-handoff-model)
- [5. JSON Schema Contracts](#5-json-schema-contracts)
- [6. Deterministic Tooling Matrix](#6-deterministic-tooling-matrix)

---

## 1. Two-Tier Multi-Skill OS Architecture

```mermaid
flowchart TD
    Start(["User Idea, Existing Repo, or Release Update"]) --> P1["1. skill-planner\nPlan Architecture & skill-spec.json"]
    P1 --> A1{"Checkpoint 1: skill-audit\nHarsh Plan Audit (1x-2x)"}
    A1 -- "Flaws Found" --> P1
    A1 -- "Approved" --> Mode{"New or Existing?"}
    Mode -- "Build New" --> P2["2. skill-creator\nTwo-Layer Intake + scaffold_skill.py"]
    Mode -- "Edit / Upgrade" --> P3["3. skill-edit\n--inspect + Surgical Edit / Refactor"]
    P2 & P3 --> P4["4. skill-docs\nFlagship README + Mermaid Docs + Dual LICENSE"]
    P4 --> P5["5. skill-evals\nTrigger Benchmarks + Description Optimizer"]
    P5 --> A2{"Checkpoint 2 & 3: skill-audit\nHarsh Audit + Crash Test + Naming + Readme MCP"}
    A2 -- "Fix Needed" --> P3
    A2 -- "PASS" --> P7["7. skill-packager\nGit-Ready Reset + Verified .skill & Dot-Safe .zip"]
    P7 --> Ship(["Ready for GitHub, Claude.ai & Coding Agents"])
```

---

## 2. End-to-End Readme Studio MCP Integration

`skill-architect` connects dynamically to **[Readme Studio](https://readme.scribenovo.com) MCP** from Stage 1 (`skill-planner`) through Stage 7 (`skill-packager`) — see [docs/mcp_setup.md](mcp_setup.md), [skills/skill-planner/references/readme-studio-mcp.md](../skills/skill-planner/references/readme-studio-mcp.md), and [skills/skill-audit/references/readme-studio-mcp.md](../skills/skill-audit/references/readme-studio-mcp.md):

- **Dynamic discovery (never hardcoded):** Loads `readme://skills/readme-collab`, polls `get_session_status` (for `[HUMAN MESSAGE THREAD]` and `open_comments`) before edit turns, uploads standard repos in one `create_live_workspace` call (`manage_workspace_upload` for 100–1,000+ files), and uses whichever MCP tools fit the stage.
- **Proactive connect offer:** If `readme` MCP is not connected, offers to help configure it using [docs/mcp_setup.md](mcp_setup.md) while falling back cleanly to pure-Python offline engines.
- **Zero repo litter:** Never writes hidden session folders inside target repositories.

---

## 3. Complete File Architecture Map (What Every Folder Does)

```text
skill-architect/
├── SKILL.md                             # Root workspace orchestrator (repo ops only; 0% trigger overlap)
├── AGENTS.md · CLAUDE.md · GEMINI.md    # Thin cross-agent auto-boot pointers (zero duplicated rules)
├── ROUTING.md                           # Master switchboard mapping all 7 Tier A + 2 Tier B skills
├── README.md                            # Flagship GitHub landing page
├── LICENSE.md                           # MIT + User Responsibility & No Author Liability disclaimer (Ayan Khan)
├── install.sh                           # Installs all 7 Tier A skills (or 1 standalone skill via --only <name>)
├── .claude-plugin/                      # Claude Code plugin & marketplace manifests (v1.0.0)
├── .cursor/rules/skill-architect.mdc    # On-demand Cursor rule (with YAML name:)
├── .github/
│   ├── copilot-instructions.md          # Thin GitHub Copilot pointer
│   └── workflows/release-check.yml      # Automated 6-gate GitHub Actions CI on push & PR
├── .agents/
│   ├── skills.json                      # Bridges Tier A ("skills") + Tier B (".agents/skills")
│   ├── rules/AGENTS.md                  # Single Source of Truth for canonical operating rules
│   └── skills/                          # TIER B — 2 Internal Agent Engine Skills ONLY
│       ├── skill-interact/              #   -> Handoff bus, spec guard, standalone fallback & 3 audit checkpoints
│       └── skill-self-heal/             #   -> Zero-deflection error triage, Two-Tier guard & invariant repair
├── skills/                              # TIER A — 7 Standalone-First User-Facing Skills ONLY (uniform layout!)
│   ├── skill-planner/                   #   1. Architecture & upgrade planning (plan.md + skill-spec.json + evals)
│   ├── skill-creator/                   #   2. Questions + Two-Layer Intake + Greenfield Build (scaffold_skill.py + evals)
│   ├── skill-edit/                      #   3. Surgical edit, existing-skill upgrade & monolith refactor (+ evals)
│   ├── skill-docs/                      #   4. Flagship README, Mermaid docs & synced dual LICENSE.md (+ evals)
│   ├── skill-evals/                     #   5. Behavioural evals & YAML description optimizer (run_evals.py + evals)
│   ├── skill-audit/                     #   6. Harsh audit + crash test + naming/arch check (audit_skill.py, crash_test_skill.py + evals)
│   └── skill-packager/                  #   7. Verified Claude.ai .skill + dot-file-safe .zip packager (package_skill.py + evals)
├── commands/COMMANDS.md                 # Master slash-command & trigger catalog
├── schemas/                             # skill_spec.schema.json, audit_report.schema.json, eval_report.schema.json
├── governance/                          # Centralized registry (README.md, suite/ + 7 per-skill ADR & state folders)
├── docs/                                # architecture.md, flow.md, cli_reference.md, developer_guide.md, mcp_setup.md
├── scripts/                             # Root OS scripts (bridge_user_workspace, self_heal, cleanup_workspace, dev_mode)
└── temp/scratch/                        # 1-click purgeable temporary scratch folder
```

---

## 4. Standalone-First Plus Connected Handoff Model

Every Tier A skill passes the **1-Skill Standalone Test**:
- Install **just one** skill (e.g., `bash install.sh claude --only skill-audit` or upload `skill-packager.skill` to Claude.ai) and it delivers a complete, valuable result on its own.
- Install the **full suite** and Tier B [skill-interact](../.agents/skills/skill-interact/SKILL.md) automatically shares `skill-spec.json`, `audit-report.json`, and `eval-report.json` across stages while firing `skill-audit` at 3 mandatory checkpoints.

---

## 5. JSON Schema Contracts

- [schemas/skill_spec.schema.json](../schemas/skill_spec.schema.json) — Target skill spec (`name`, `pattern`, `surface`, `target_agents`, `with_evals`, `with_ci`, `version`, `author`).
- [schemas/audit_report.schema.json](../schemas/audit_report.schema.json) — JSON output from `skills/skill-audit/engine/audit_skill.py --json`.
- [schemas/eval_report.schema.json](../schemas/eval_report.schema.json) — JSON output from `skills/skill-evals/engine/run_evals.py --json`.

---

## 6. Deterministic Tooling Matrix

| Script | Owning Skill / Layer | Key Commands & Flags |
|---|---|---|
| [skills/skill-creator/engine/scaffold_skill.py](../skills/skill-creator/engine/scaffold_skill.py) | `skill-creator` | `--name`, `--pattern cohesive\|os`, `--surface local\|web\|both`, `--agents`, `--with-evals`, `--with-ci`, `--out` |
| [skills/skill-evals/engine/run_evals.py](../skills/skill-evals/engine/run_evals.py) | `skill-evals` | `--target <repo>`, `--json` (42-case eval validation + trigger precision/recall) |
| [skills/skill-audit/engine/audit_skill.py](../skills/skill-audit/engine/audit_skill.py) | `skill-audit` | `--target <repo>`, `--inspect`, `--json` (links, `#anchors`, orphans, naming, Two-Tier, tokens, portability) |
| [skills/skill-audit/engine/crash_test_skill.py](../skills/skill-audit/engine/crash_test_skill.py) | `skill-audit` | `--target <repo>`, `--json` (adversarial `--help`, bad flags, bad paths, smoke tests) |
| [skills/skill-packager/engine/package_skill.py](../skills/skill-packager/engine/package_skill.py) | `skill-packager` | `--target <repo>`, `--mode skill\|repo-zip\|both`, `--skill <name>`, `--out <dir>`, `--json` |
| [scripts/bridge_user_workspace.py](../scripts/bridge_user_workspace.py) | Root OS Layer | `init`, `sync`, `status`, `scan`, `save-ref`, `get-path` |
| [scripts/self_heal.py](../scripts/self_heal.py) | Root OS Layer | *(no args)*, `--quiet` (Two-Tier boundary + full AST) |
| [scripts/cleanup_workspace.py](../scripts/cleanup_workspace.py) | Root OS Layer | `--all`, `--keep-user-files`, `--git-ready`, `--dry-run` |
| [scripts/dev_mode.py](../scripts/dev_mode.py) | Root OS Layer | `init`, `status`, `bump`, `release-check` (6 gates), `clean` |
