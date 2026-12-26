# skill-architect — Universal Agent Entry Pointer (`AGENTS.md`)

> **Single Source of Truth:** Do not duplicate operational rules here. All canonical rules live in [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md).

## Mandatory Startup Sequence (Antigravity, Cursor, Codex, Windsurf, Copilot, OpenCode)

1. Read [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md).
2. Open [ROUTING.md](ROUTING.md) to dispatch to the single matching Tier A skill under `skills/` (coordinated by Tier B `.agents/skills/skill-interact/` and `.agents/skills/skill-self-heal/`).
3. On local coding agents, check references via `python -B scripts/bridge_user_workspace.py scan` and confirm before binding.
