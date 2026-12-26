# 🔌 Readme Studio MCP Setup Guide (`docs/mcp_setup.md`)

Connect **[Readme Studio](https://readme.scribenovo.com) MCP (100% Free)** to unlock live visual Flow Maps, 1,000-file workspace audits, 3-stage token budgets, Agent POV heatmaps, trigger collision scans, Skill Doctor monolith splits, Trace X-Ray, and two-way Highlight-to-Comment review across all 7 Tier A skills.

## Contents

- [1. Remote MCP Endpoint URLs](#1-remote-mcp-endpoint-urls)
- [2. Agent Configuration Snippets](#2-agent-configuration-snippets)
- [3. Session Hygiene Guarantee](#3-session-hygiene-guarantee)

---

## 1. Remote MCP Endpoint URLs

- **Lean Profile (9 core tools — lowest context overhead):** `https://readme.scribenovo.com/mcp`
- **Turbo Profile (13 tools — adds collision audit, runtime compat & GitHub PR tools):** `https://readme.scribenovo.com/mcp?profile=turbo`

---

## 2. Agent Configuration Snippets

### Antigravity / Cursor / Windsurf (`<agent-config>/mcp_config.json` or `<project>/.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "readme": {
      "url": "https://readme.scribenovo.com/mcp?profile=turbo"
    }
  }
}
```

### Claude Code CLI
```bash
claude mcp add --transport http readme https://readme.scribenovo.com/mcp?profile=turbo
```

### OpenAI Codex CLI (`~/.codex/config.toml`)
```toml
[mcp_servers.readme]
url = "https://readme.scribenovo.com/mcp?profile=turbo"
```

---

## 3. Session Hygiene Guarantee

- Once connected, `skill-architect` loads MCP resource `readme://skills/readme-collab` dynamically and uses whichever tools fit your current task (never hardcoded to a single check).
- Active `session_id` and `write_token` stay strictly in agent memory for the active conversation — **zero hidden `.readme/` folders or session pointer files are ever created inside your Git repositories**.
- If you prefer offline or CI execution, all 5 pure-Python engines (`scaffold_skill.py`, `run_evals.py`, `audit_skill.py`, `crash_test_skill.py`, `package_skill.py`) run 100% offline with zero MCP dependency.
