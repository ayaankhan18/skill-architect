# 🧭 skill-architect — Master Intent & Skill Routing Switchboard (`ROUTING.md`)

**Root Entry Pointers:** [SKILL.md](SKILL.md) · [AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) · [GEMINI.md](GEMINI.md) · **Canonical Rules:** [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) · **Two-Tier Bridge:** [.agents/skills.json](.agents/skills.json)

---

## 1. Tier A — 7 Standalone-First User-Facing Skills (`skills/` ONLY)

Every skill below works **100% standalone** AND chains automatically via optional `skill-spec.json` / `audit-report.json` handoffs through `skill-interact`:

| Stage | Slash Command | Target Skill (`SKILL.md`) | Private Sub-Workflows & Engines | Primary Output |
|---:|---|---|---|---|
| **1** | `/plan-skill` | [skill-planner](skills/skill-planner/SKILL.md) | [plan-new-skill.md](skills/skill-planner/workflows/plan-new-skill.md) · [plan-multi-skill-os.md](skills/skill-planner/workflows/plan-multi-skill-os.md) · [plan-upgrade.md](skills/skill-planner/workflows/plan-upgrade.md) · [readme-studio-mcp.md](skills/skill-planner/references/readme-studio-mcp.md) | Harsh-audited `plan.md` + `skill-spec.json` |
| **2** | `/new-skill` | [skill-creator](skills/skill-creator/SKILL.md) | [create-new-skill.md](skills/skill-creator/workflows/create-new-skill.md) · [intake-qa-principles.md](skills/skill-creator/references/intake-qa-principles.md) · [environment-aware-refs.md](skills/skill-creator/references/environment-aware-refs.md) · [scaffold_skill.py](skills/skill-creator/engine/scaffold_skill.py) | Tailored greenfield skill repo (`--surface`, `--agents`, `--with-evals`, `--with-ci`) |
| **3** | `/edit-skill` | [skill-edit](skills/skill-edit/SKILL.md) | [upgrade-existing-skill.md](skills/skill-edit/workflows/upgrade-existing-skill.md) · [refactor-monolith.md](skills/skill-edit/workflows/refactor-monolith.md) · [add-feature.md](skills/skill-edit/workflows/add-feature.md) · [native-checker-preservation.md](skills/skill-edit/references/native-checker-preservation.md) | Upgraded/refactored repo preserving native checkers |
| **4** | `/docs-skill` · `/license-check` | [skill-docs](skills/skill-docs/SKILL.md) | [write-readme.md](skills/skill-docs/workflows/write-readme.md) · [write-architecture-docs.md](skills/skill-docs/workflows/write-architecture-docs.md) · [sync-licenses.md](skills/skill-docs/workflows/sync-licenses.md) · [github-readme-standard.md](skills/skill-docs/references/github-readme-standard.md) · [licensing-and-disclaimers.md](skills/skill-docs/references/licensing-and-disclaimers.md) | Flagship `README.md`, Mermaid `docs/` & synced dual `LICENSE.md` |
| **5** | `/eval-skill` | [skill-evals](skills/skill-evals/SKILL.md) | [author-evals.md](skills/skill-evals/workflows/author-evals.md) · [run-trigger-evals.md](skills/skill-evals/workflows/run-trigger-evals.md) · [optimize-description.md](skills/skill-evals/workflows/optimize-description.md) · [run_evals.py](skills/skill-evals/engine/run_evals.py) | Validated `evals.json`, `eval-report.json` & tuned YAML `description:` |
| **6** | `/audit-skill` | [skill-audit](skills/skill-audit/SKILL.md) | [audit-plan.md](skills/skill-audit/workflows/audit-plan.md) · [audit-repo-and-crash-test.md](skills/skill-audit/workflows/audit-repo-and-crash-test.md) · [audit-naming-and-architecture.md](skills/skill-audit/workflows/audit-naming-and-architecture.md) · [audit-release-regression.md](skills/skill-audit/workflows/audit-release-regression.md) · [audit_skill.py](skills/skill-audit/engine/audit_skill.py) · [crash_test_skill.py](skills/skill-audit/engine/crash_test_skill.py) | 3-checkpoint harsh audit + crash test + live Readme Studio MCP review |
| **7** | `/package-skill` | [skill-packager](skills/skill-packager/SKILL.md) | [package-claude-skill.md](skills/skill-packager/workflows/package-claude-skill.md) · [package-repo-zip.md](skills/skill-packager/workflows/package-repo-zip.md) · [prepare-release.md](skills/skill-packager/workflows/prepare-release.md) · [package_skill.py](skills/skill-packager/engine/package_skill.py) | CRC-verified `<skill-name>.skill` + dot-file-safe `<repo>.zip` + release checklist |

---

## 2. Tier B — 2 Internal Agent Engine Skills (`.agents/skills/` ONLY)

| Internal Skill | Role | Private Workflows |
|---|---|---|
| [skill-interact](.agents/skills/skill-interact/SKILL.md) | Handoff bus (`skill-spec.json` / `audit-report.json`), standalone-first fallback & 3 recurring `skill-audit` checkpoint gates | [handoff-protocol.md](.agents/skills/skill-interact/workflows/handoff-protocol.md) · [checkpoint-gates.md](.agents/skills/skill-interact/workflows/checkpoint-gates.md) |
| [skill-self-heal](.agents/skills/skill-self-heal/SKILL.md) | Zero-deflection error diagnosis, Two-Tier boundary guard & AST/invariant auto-repair | [runtime-triage.md](.agents/skills/skill-self-heal/workflows/runtime-triage.md) · [invariant-repair.md](.agents/skills/skill-self-heal/workflows/invariant-repair.md) |

---

## 3. Root OS Scripts, CI & MCP Setup

| Operation | Command / Guide | Reference |
|---|---|---|
| **Connect Free Readme Studio MCP** | Remote MCP (`https://readme.scribenovo.com/mcp?profile=turbo`) | [docs/mcp_setup.md](docs/mcp_setup.md) |
| **Local Reference Dropzone Scan (Confirm First)** | `python -B scripts/bridge_user_workspace.py scan` | [docs/cli_reference.md](docs/cli_reference.md) |
| **Two-Tier Invariants & AST Self-Heal** | `python -B scripts/self_heal.py` | [docs/developer_guide.md](docs/developer_guide.md) |
| **Git-Ready Cleanup & Reset** | `python -B scripts/cleanup_workspace.py --git-ready` | [docs/developer_guide.md](docs/developer_guide.md) |
| **6-Gate Pre-Push Release Check & GitHub CI** | `python -B scripts/dev_mode.py release-check` | [.github/workflows/release-check.yml](.github/workflows/release-check.yml) |
