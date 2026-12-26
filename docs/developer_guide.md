# 🛠️ skill-architect — Developer & Maintainer Guide (`docs/developer_guide.md`)

## Contents

- [1. Maintainer Quick Start (`scripts/dev_mode.py`)](#1-maintainer-quick-start-scriptsdev_modepy)
- [2. Two-Tier Modularization Rules](#2-two-tier-modularization-rules)
- [3. Pre-Push 6-Gate Release Checklist](#3-pre-push-6-gate-release-checklist)

---

## 1. Maintainer Quick Start (`scripts/dev_mode.py`)

```bash
python -B scripts/dev_mode.py init --feature <feature-slug>
python -B scripts/dev_mode.py status
python -B scripts/dev_mode.py release-check
python -B scripts/dev_mode.py clean
```

## 2. Two-Tier Modularization Rules
- **Tier A (`skills/` ONLY):** 7 standalone-first user-facing skills (`skill-planner`, `skill-creator`, `skill-edit`, `skill-docs`, `skill-evals`, `skill-audit`, `skill-packager`), each following the exact uniform layout (`SKILL.md`, `VERSION`, `CHANGELOG.md`, `LICENSE.md`, `workflows/`, `references/` [where applicable], `engine/` [where applicable], `skills/<name>/evals/evals.json`).
- **Tier B (`.agents/skills/` ONLY):** 2 internal engine skills (`skill-interact`, `skill-self-heal`), bridged via [.agents/skills.json](../.agents/skills.json). Never cross-copy across tiers.
- **Zero Hardcoded Example Repos:** Always write generic `<skill-name>` and `<path-to-your-skill>` placeholders instead of personal project names.
- Keep all engine scripts strictly Python 3.9+ standard-library only (zero `pip install` needed) and never bump SemVer without explicit approval (`python -B scripts/dev_mode.py bump <X.Y.Z>`).

## 3. Pre-Push 6-Gate Release Checklist
- Confirm [.gitignore](../.gitignore) guards `.dev/`, `__pycache__/`, and `node_modules/`.
- Confirm [.github/workflows/release-check.yml](../.github/workflows/release-check.yml) stays green on push & PR.
```bash
python -B scripts/cleanup_workspace.py --git-ready
python -B scripts/dev_mode.py release-check
```
Confirm all 6 gates (`Version Alignment`, `Git Hygiene`, `Self-Heal & AST`, `Licences & Schemas`, `Audit & Evals`, and `Crash-Test`) report **`VERDICT: READY TO TAG & PUSH`**.
