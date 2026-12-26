# 💻 skill-architect — CLI Reference Manual (`docs/cli_reference.md`)

> Replace `<skill-name>` and `<path-to-your-skill>` below with your actual skill slug or target folder path.

## Contents

- [1. Tier A Skill Engines (`skills/*/engine/`)](#1-tier-a-skill-engines-skillsengine)
- [2. Root OS Automation Layer (`scripts/` — Run from Repository Root)](#2-root-os-automation-layer-scripts--run-from-repository-root)

---

## 1. Tier A Skill Engines (`skills/*/engine/`)

### `skill-creator` — `scaffold_skill.py`
```bash
# Full hybrid skill (Local + Web Chatbots) with starter evals & GitHub Actions CI
python -B skills/skill-creator/engine/scaffold_skill.py \
  --name <skill-name> --title "<Skill Title>" --tagline "<One-line value proposition>" \
  --pattern cohesive --surface both --agents all --with-evals --with-ci \
  --hub "<Hub Name>" --author "Ayan Khan" --github ayaankhan18 --out ../<skill-name>

# Claude Code ONLY local skill (zero .cursor/, .github/, or GEMINI.md clutter)
python -B skills/skill-creator/engine/scaffold_skill.py \
  --name <skill-name> --surface local --agents claude --out ../<skill-name>

# Web Chatbots ONLY skill (pure Ask-in-Chat; omits Plane 2 bridge & install.sh)
python -B skills/skill-creator/engine/scaffold_skill.py \
  --name <skill-name> --surface web --with-evals --out ../<skill-name>
```

### `skill-evals` — `run_evals.py`
```bash
python -B skills/skill-evals/engine/run_evals.py --target .
python -B skills/skill-evals/engine/run_evals.py --target <path-to-your-skill> --json
```

### `skill-audit` — `audit_skill.py` & `crash_test_skill.py`
```bash
# Offline structural health audit (links, #anchors, orphans, naming, Two-Tier, tokens, portability)
python -B skills/skill-audit/engine/audit_skill.py --target .
python -B skills/skill-audit/engine/audit_skill.py --target <path-to-your-skill>

# Upgrade Inspector (Already Exists vs Missing vs Native Checkers Found)
python -B skills/skill-audit/engine/audit_skill.py --inspect --target <path-to-your-skill>

# Adversarial CLI crash test suite
python -B skills/skill-audit/engine/crash_test_skill.py --target .
python -B skills/skill-audit/engine/crash_test_skill.py --target <path-to-your-skill>
```

### `skill-packager` — `package_skill.py`
```bash
# Build both dot-file-safe repo .zip AND portable Claude.ai .skill archive(s) with CRC verify
python -B skills/skill-packager/engine/package_skill.py --target <path-to-your-skill> --mode both --out ../

# Package a single standalone skill for Claude.ai
python -B skills/skill-packager/engine/package_skill.py --target . --mode skill --skill <skill-name> --out ../

# Package a dot-file-preserving full repo .zip (fixes Windows Explorer missing dot-folders)
python -B skills/skill-packager/engine/package_skill.py --target <path-to-your-skill> --mode repo-zip --out ../
```

---

## 2. Root OS Automation Layer (`scripts/` — Run from Repository Root)

```bash
# Dual-Plane hub bridge (~/Downloads/Skill Architect User/skill-architect/)
python -B scripts/bridge_user_workspace.py init|sync|status
python -B scripts/bridge_user_workspace.py scan [--project <project-slug>]
python -B scripts/bridge_user_workspace.py save-ref --file ./brief.md --kind briefs

# Two-Tier invariants & Python AST self-heal
python -B scripts/self_heal.py

# Hygiene & Git-ready reset
python -B scripts/cleanup_workspace.py --all --dry-run
python -B scripts/cleanup_workspace.py --git-ready

# Maintainer mode & 6-gate release check
python -B scripts/dev_mode.py init --feature <feature-slug>
python -B scripts/dev_mode.py status
python -B scripts/dev_mode.py bump <X.Y.Z> --dry-run
python -B scripts/dev_mode.py release-check
python -B scripts/dev_mode.py clean
```
