# Blueprint: Environment-Aware References & Dual-Plane Hub (`blueprints/environment-aware-refs.md`)

Every skill must behave naturally in **both** Local Coding Agents and Web Chatbots without leaking local paths into web chats or cluttering `~/Downloads/` with dozens of separate user folders.

## 1. Local Coding Agents (Persistent Local Filesystem)
*Applies to: Antigravity, Claude Code, Cursor, OpenAI Codex, Windsurf, Gemini CLI, GitHub Copilot.*

- **Unified Plane 2 Hub:** Group related skills under one clean hub folder (e.g., `~/Downloads/PSD Skill User/<skill-slug>/` or `~/Downloads/<Suite> User/<skill-slug>/`) containing:
  - `~/Downloads/<Hub>/index.md` — Shared parent hub auto-updated by every skill's `bridge_user_workspace.py`.
  - `~/Downloads/<Hub>/<skill-slug>/index.md` — Per-skill Mission Control Dashboard.
  - `~/Downloads/<Hub>/<skill-slug>/reference/` — Client/project input dropzone.
  - `~/Downloads/<Hub>/<skill-slug>/outputs/` — Final deliverables shelf.
- **Scan-Then-Confirm Rule (NEVER Blindly Auto-Bind):**
  1. Run `python -B scripts/bridge_user_workspace.py scan` before asking for files.
  2. If files exist, list them and ask: *"I see these files in your reference folder — should I use them for this run, or would you like to provide different images or files?"*
  3. Bind them only after user confirmation.
- **Persist Chat Uploads:** If the folder is empty, ask once in chat. Whenever a user attaches assets in chat to a local agent, save a copy into `reference/` via `scripts/bridge_user_workspace.py save-ref` (never write inside `skills/<slug>/`).

## 2. Web Chatbots with Code Execution (No Persistent Local Filesystem)
*Applies to: Claude.ai (`.skill` zip upload), ChatGPT / Gemini web with code execution.*

- **Skip Plane 2 Completely:** Never ask web chatbot users to place files in `~/Downloads/...`.
- **Pure Ask-in-Chat Flow:** Ask for required inputs directly as chat attachments, process inside the session workspace, and return downloadable output files (plus a reusable source zip or kit) directly in chat.
