# 🎛️ skill-architect — Master Command & Trigger Catalog (`commands/COMMANDS.md`)

| Command | Natural-Language Trigger Examples | Target Skill & Backing Engine |
|---|---|---|
| `/plan-skill` | *"Plan a new skill or multi-skill OS before writing code"* | [skill-planner](../skills/skill-planner/SKILL.md) -> Checkpoint 1 `skill-audit` (1x–2x harsh plan audit) + optional live Readme Studio plan preview |
| `/new-skill` | *"Create and build a brand-new cross-agent skill from scratch"* | [skill-creator](../skills/skill-creator/SKILL.md) -> Two-Layer Intake + `scaffold_skill.py` (`--surface`, `--agents`, `--with-evals`, `--with-ci`) |
| `/edit-skill` | *"Upgrade my existing skill folder or split a monolith SKILL.md"* | [skill-edit](../skills/skill-edit/SKILL.md) -> `audit_skill.py --inspect` + native checker preservation -> Checkpoint 3 regression audit |
| `/docs-skill` | *"Write or redesign flagship README.md, Mermaid docs & dual LICENSE"* | [skill-docs](../skills/skill-docs/SKILL.md) -> `github-readme-standard.md` + `licensing-and-disclaimers.md` |
| `/eval-skill` | *"Test trigger accuracy, grade evals & tune YAML description"* | [skill-evals](../skills/skill-evals/SKILL.md) -> `skills/skill-evals/engine/run_evals.py` |
| `/audit-skill` | *"Run harsh audit, crash test, naming check & Readme Studio MCP review"* | [skill-audit](../skills/skill-audit/SKILL.md) -> dynamic **Readme Studio MCP** + `audit_skill.py` + `crash_test_skill.py` |
| `/package-skill` | *"Build verified Claude.ai .skill and dot-file-safe repo .zip"* | [skill-packager](../skills/skill-packager/SKILL.md) -> `skills/skill-packager/engine/package_skill.py --mode both` |
| `/scan-refs` | *"Check my Skill Architect reference folder"* | *(Local Agents)* `python -B scripts/bridge_user_workspace.py scan` (always confirm before binding) |
| `/cleanup` | *"Reset workspace before pushing"* | `python -B scripts/cleanup_workspace.py --git-ready` |
| `/release-check` | *"Run all 6 pre-push gates"* | `python -B scripts/dev_mode.py release-check` |
