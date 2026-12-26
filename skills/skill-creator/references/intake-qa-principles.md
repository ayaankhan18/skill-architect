# Reference: Dynamic + Mandatory Pre-Development Intake (`skill-creator/references/intake-qa-principles.md`)

Never scaffold files blindly before understanding the user's real requirements — and never interrogate them with a 20-question quiz. Use a crisp **Two-Layer Intake** (recommended option first, 3–4 quick choices max).

## Layer 1 — Permanent Mandatory Questions (ALWAYS Ask Unless Already Stated)

### Q1. Target Runtime Surface (3 Options — Directly Changes Repo Architecture)
1. **Both Local Coding Agents & Web Chatbots (`Claude.ai`, etc.)** *(Recommended when building shareable/public skills)* -> Full hybrid: unified Plane 2 hub (`~/Downloads/<Hub Name>/<skill-name>/`) with Scan-Then-Confirm for local agents + pure Ask-in-Chat `.skill` zip for web chatbots.
2. **Local Coding Agents Only** -> Full Plane 2 bridge & local OS scripts; omits web-chatbot `.skill` packaging boilerplate.
3. **Web Chatbots Only (`Claude.ai`, etc.)** -> Ultra-lean pure Ask-in-Chat skill (`skills/<skill-name>/` + `.skill` packaging); **skips** `scripts/bridge_user_workspace.py`, skips Plane 2 `~/Downloads/...` folders, and skips `install.sh`.

### Q2. Target Coding Agents (Controls EXACT Dot-Files Generated — Zero Unwanted Clutter!)
*(Skip only if Q1 = "Web Chatbots Only".)*
Think dynamically from what the user asked when picking the recommended default: if they named a single tool (e.g., *"for Claude Code"*), recommend that single agent; if they want a public/universal skill or didn't specify, recommend **All major agents**:
- **All major agents** -> `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/<skill-name>.mdc`, `.github/copilot-instructions.md`, `.claude-plugin/`, `install.sh`
- **Claude Code only** -> `CLAUDE.md`, `.claude-plugin/`, `install.sh` *(no `.github/`, no `.cursor/`, no `GEMINI.md`!)*
- **Antigravity only** -> `AGENTS.md`, `.agents/rules/AGENTS.md`, `install.sh`
- **Cursor only** -> `AGENTS.md`, `.cursor/rules/<skill-name>.mdc`, `install.sh`
- **Custom subset** -> Any exact combination of `claude`, `antigravity`, `cursor`, `codex`, `gemini`, `copilot`

## Layer 2 — Dynamic Domain Questions (1–2 Targeted Questions Based on the Brief)
Generate only the 1–2 questions that genuinely change how this specific skill works, for example:
- **Architecture Pattern:** `1 Cohesive Portable Skill` (focused studio) vs `Two-Tier Multi-Skill OS` (3+ standalone collaborating domain skills).
- **Domain Inputs & Quality Gates:** Ready-file vs demo/stock assets, visual/text balance, external APIs/MCPs, or behavioural eval cases (`--with-evals`) & GitHub Actions CI (`--with-ci`).
- **Unified Plane 2 Hub Name** *(Local/Both only)*: Join an existing user hub folder (e.g., `<Suite> User` — illustrative placeholder only; always use the user's chosen hub name) or create a dedicated hub.

## Anti-Interrogation Rules
- Read what the user already wrote first — never re-ask answered items.
- Put the context-appropriate recommendation FIRST marked `(recommended)`.
- If the user says *"default"*, *"recommended"*, *"you decide"*, or *"I don't know"*, take the recommended options, state all assumptions in one line, and proceed.
- Never invent real commercial facts, prices, phones, addresses, or unverified test results.
