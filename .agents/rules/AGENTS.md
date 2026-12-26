# skill-architect — Core Operational Rules (`AGENTS.md`)

> [!IMPORTANT]
> **Single Source of Truth:** All canonical rules for the `skill-architect` Two-Tier Multi-Skill OS live here. Root entry pointers (`SKILL.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/skill-architect.mdc`, `.github/copilot-instructions.md`) must stay thin and never duplicate these rules.

---

## 1. Strict Two-Tier Skill Boundary & Progressive Disclosure
> [!CAUTION]
> **Never Cross-Copy Across Tiers:**
> - **Tier A — 7 Standalone-First User-Facing Skills (`skills/` ONLY):** `skill-planner`, `skill-creator`, `skill-edit`, `skill-docs`, `skill-evals`, `skill-audit`, `skill-packager`. Never copy these into `.agents/skills/`.
> - **Tier B — 2 Internal Agent Engine Skills (`.agents/skills/` ONLY):** `skill-interact`, `skill-self-heal`. Never copy these into root `skills/`.
> - Both directories are bridged via `.agents/skills.json` and enforced by `scripts/self_heal.py`.

1. **Standalone-First + Connected Portability:** Every Tier A skill folder (`skills/<name>/`) is 100% self-contained with its own private `workflows/`, `references/`, `engine/` (where applicable), `skills/<name>/evals/evals.json`, `VERSION`, `CHANGELOG.md`, and synced `LICENSE.md`. Every Tier A skill must produce a complete, useful deliverable when installed alone, and share optional `skill-spec.json` / `audit-report.json` handoffs via `skill-interact` when chained together.
2. **Progressive Disclosure Only:** Consult [ROUTING.md](../../ROUTING.md), load only the single matching `SKILL.md`, and read only the private sub-workflows needed for the active task. Never write user projects or generated skills inside `skills/`.

---

## 2. Environment-Aware Dual-Plane Persistence (Local Agents vs Web Chatbots)
- **Local Coding Agents** *(Antigravity, Claude Code, Cursor, Codex, Windsurf, Gemini CLI)*:
  - Use Plane 2 at **`~/Downloads/Skill Architect User/skill-architect/`** (`reference/` for briefs/specs and `outputs/` for plans, audits & packaged archives), auto-synced into `~/Downloads/Skill Architect User/index.md`.
  - **Scan-Then-Confirm Rule (Never Blindly Auto-Bind):** Run `python -B scripts/bridge_user_workspace.py scan` first. If files exist, list them and ask: *"I see these files in your reference folder — should I use them for this run, or would you like to provide different files?"* Persist chat uploads via `save-ref`.
- **Web Chatbots (`Claude.ai`, etc.):**
  - Skip Plane 2 completely and use pure Ask-in-Chat attachments and downloadable outputs.

---

## 3. Lifecycle Checkpoints, Dynamic Readme Studio MCP & Quality Standards
1. **Two-Layer Pre-Development Intake (`skill-planner` / `skill-creator`):** Always ask 1–2 dynamic domain questions plus two permanent questions: **Runtime Surface** (`Local Coding Agents Only`, `Web Chatbots Only`, or `Both`) and **Target Coding Agents** (generate ONLY entry/dot-files for selected agents — zero unwanted `.github/`, `.cursor/`, or `GEMINI.md` clutter).
2. **3 Recurring `skill-audit` Checkpoints (Auto-Wired via `skill-interact`):**
   - **Checkpoint 1 — Post-Plan:** Mandatory 1x harsh audit on `plan.md` + `skill-spec.json` (2x max if flaws are found) *before* writing code.
   - **Checkpoint 2 — Post-Build:** Harsh architecture, file-naming, crash-test (`crash_test_skill.py`), and link/token audit after `skill-creator`.
   - **Checkpoint 3 — Post-Edit & Pre-Release:** Full regression audit + crash test + native-checker check after `skill-edit` or before releasing a new version via `skill-packager`.
3. **End-to-End Dynamic Readme Studio MCP:** When `readme` MCP is connected, load `readme://skills/readme-collab`, poll `get_session_status` before edit turns, and use whichever MCP tools fit the current stage — from visual plan review in `skill-planner` through live diffs in `skill-creator`/`skill-edit`/`skill-docs` to full `analyze_skill_workspace`, collision audits, Skill Doctor, Trace X-Ray, and Highlight-to-Comment review in `skill-audit`/`skill-evals`. If not connected, proactively offer to help connect it (see [docs/mcp_setup.md](../../docs/mcp_setup.md)) and fall back cleanly to offline Python engines. Never create hidden session folders inside skill repositories.
4. **Zero Hardcoded Example Repos & Plain Naming:** Never hardcode unrelated personal repository names into generic skill instructions or CLI commands — always use `<skill-name>`, `../<your-skill-repo>`, and `<Hub Name>` placeholders (and explicitly mark any abstract teaching example as non-binding). Use plain, understandable filenames everywhere, keep root `LICENSE.md` and every `skills/<name>/LICENSE.md` byte-identical with the **Ayan Khan (`ayaankhan18`)** User Responsibility & No Author Liability disclaimer, and never bump SemVer (`v1.0.0` default) unless explicitly requested.
5. **Pre-Push Release Gate:** Before declaring any skill or release ready, verify `audit_skill.py`, `crash_test_skill.py`, `scripts/self_heal.py`, and `scripts/dev_mode.py release-check` pass with `Exit Code 0`.
