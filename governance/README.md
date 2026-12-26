# 🏛️ Governance Registry (`governance/README.md`)

Centralized administrative, architecture-decision, and operational-state registry for the **`skill-architect`** Two-Tier Multi-Skill OS (`7 Tier A + 2 Tier B`, `v1.0.0`).

## Suite-Wide Governance (`governance/suite/`)
- [Suite Architecture Decision Log (`governance/suite/DECISION-LOG.md`)](suite/DECISION-LOG.md)
- [Suite Operating State (`governance/suite/OPERATING-STATE.md`)](suite/OPERATING-STATE.md)
- [User Quick Guide (`governance/suite/README-USER.md`)](suite/README-USER.md)

## Tier A — 7 Standalone-First User-Facing Skills (`skills/`)

| # | Skill | Entry (`SKILL.md`) | Version | Changelog | License | Governance Records |
|---:|---|---|---|---|---|---|
| 1 | **`skill-planner`** | [SKILL.md](../skills/skill-planner/SKILL.md) | [v1.0.0](../skills/skill-planner/VERSION) | [CHANGELOG.md](../skills/skill-planner/CHANGELOG.md) | [LICENSE.md](../skills/skill-planner/LICENSE.md) | [DECISION-LOG.md](skill-planner/DECISION-LOG.md) · [OPERATING-STATE.md](skill-planner/OPERATING-STATE.md) |
| 2 | **`skill-creator`** | [SKILL.md](../skills/skill-creator/SKILL.md) | [v1.0.0](../skills/skill-creator/VERSION) | [CHANGELOG.md](../skills/skill-creator/CHANGELOG.md) | [LICENSE.md](../skills/skill-creator/LICENSE.md) | [DECISION-LOG.md](skill-creator/DECISION-LOG.md) · [OPERATING-STATE.md](skill-creator/OPERATING-STATE.md) |
| 3 | **`skill-edit`** | [SKILL.md](../skills/skill-edit/SKILL.md) | [v1.0.0](../skills/skill-edit/VERSION) | [CHANGELOG.md](../skills/skill-edit/CHANGELOG.md) | [LICENSE.md](../skills/skill-edit/LICENSE.md) | [DECISION-LOG.md](skill-edit/DECISION-LOG.md) · [OPERATING-STATE.md](skill-edit/OPERATING-STATE.md) |
| 4 | **`skill-docs`** | [SKILL.md](../skills/skill-docs/SKILL.md) | [v1.0.0](../skills/skill-docs/VERSION) | [CHANGELOG.md](../skills/skill-docs/CHANGELOG.md) | [LICENSE.md](../skills/skill-docs/LICENSE.md) | [DECISION-LOG.md](skill-docs/DECISION-LOG.md) · [OPERATING-STATE.md](skill-docs/OPERATING-STATE.md) |
| 5 | **`skill-evals`** | [SKILL.md](../skills/skill-evals/SKILL.md) | [v1.0.0](../skills/skill-evals/VERSION) | [CHANGELOG.md](../skills/skill-evals/CHANGELOG.md) | [LICENSE.md](../skills/skill-evals/LICENSE.md) | [DECISION-LOG.md](skill-evals/DECISION-LOG.md) · [OPERATING-STATE.md](skill-evals/OPERATING-STATE.md) |
| 6 | **`skill-audit`** | [SKILL.md](../skills/skill-audit/SKILL.md) | [v1.0.0](../skills/skill-audit/VERSION) | [CHANGELOG.md](../skills/skill-audit/CHANGELOG.md) | [LICENSE.md](../skills/skill-audit/LICENSE.md) | [DECISION-LOG.md](skill-audit/DECISION-LOG.md) · [OPERATING-STATE.md](skill-audit/OPERATING-STATE.md) |
| 7 | **`skill-packager`** | [SKILL.md](../skills/skill-packager/SKILL.md) | [v1.0.0](../skills/skill-packager/VERSION) | [CHANGELOG.md](../skills/skill-packager/CHANGELOG.md) | [LICENSE.md](../skills/skill-packager/LICENSE.md) | [DECISION-LOG.md](skill-packager/DECISION-LOG.md) · [OPERATING-STATE.md](skill-packager/OPERATING-STATE.md) |

## Tier B — 2 Internal Agent Engine Skills (`.agents/skills/`)

| Internal Skill | Entry (`SKILL.md`) | Role |
|---|---|---|
| **`skill-interact`** | [SKILL.md](../.agents/skills/skill-interact/SKILL.md) | Handoff bus, `skill-spec.json` guard & 3 recurring `skill-audit` checkpoints |
| **`skill-self-heal`** | [SKILL.md](../.agents/skills/skill-self-heal/SKILL.md) | Zero-deflection error diagnosis, Two-Tier boundary guard & AST/invariant repair |
