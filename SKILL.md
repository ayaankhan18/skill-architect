---
name: skill-architect-workspace
description: "Repository bootstrapper and workspace operations hub for the skill-architect Two-Tier Multi-Skill OS. Use ONLY for workspace setup, Plane 2 hub syncing, self-heal invariant checks, git-ready cleanup, and maintainer release gates via ROUTING.md. Do NOT use directly for planning, creating, editing, documenting, evaluating, auditing, or packaging target AI skills — delegate all domain tasks through ROUTING.md to the 7 Tier A skills under skills/."
metadata:
  role: workspace-orchestrator
  version: "1.0.0"
---

# skill-architect — Root Workspace Orchestrator (`SKILL.md`)

1. **Load Canonical Operating Rules:** Read [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md).
2. **Check Local Reference Dropzone (Local Agents Only):** Run `python -B scripts/bridge_user_workspace.py scan` (always confirm before binding).
3. **Dispatch via Master Switchboard:** Open [ROUTING.md](ROUTING.md) and delegate to the matching Tier A skill (`skill-planner`, `skill-creator`, `skill-edit`, `skill-docs`, `skill-evals`, `skill-audit`, or `skill-packager`), coordinated silently by Tier B [.agents/skills/skill-interact/SKILL.md](.agents/skills/skill-interact/SKILL.md) and [.agents/skills/skill-self-heal/SKILL.md](.agents/skills/skill-self-heal/SKILL.md).
