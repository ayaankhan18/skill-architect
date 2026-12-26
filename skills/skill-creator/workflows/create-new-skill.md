# Workflow: Create a Brand-New Skill (`skill-creator/workflows/create-new-skill.md`)

Use this SOP when building a new skill repository from scratch (standalone or from `skill-planner`'s `skill-spec.json`).

## Step 1 — Bind `skill-spec.json` or Run Two-Layer Intake
If `skill-spec.json` is not already locked, follow [../references/intake-qa-principles.md](../references/intake-qa-principles.md):
1. **Mandatory Q1 — Runtime Surface (3 Options):**
   - `Both Local Coding Agents & Web Chatbots (Claude.ai)` -> `--surface both`
   - `Local Coding Agents Only` -> `--surface local`
   - `Web Chatbots Only (Claude.ai, etc.)` -> `--surface web` *(omits `bridge_user_workspace.py`, Plane 2 local folders & `install.sh`)*
2. **Mandatory Q2 — Target Coding Agents** *(skip if `--surface web`)*:
   - Recommend dynamically based on what the user asked (single agent if named; `All major agents` if general/public).
   - Map directly to `--agents all` or exact subset (e.g., `--agents claude`, `--agents antigravity,cursor`) so **zero unwanted dot-folders** are created.
3. **Dynamic Domain Questions (1–2 max):**
   - Pattern (`--pattern cohesive` vs `--pattern os`), Plane 2 hub name (`--hub "<Hub Name>"`), optional behavioural evals (`--with-evals`) & GitHub Actions CI (`--with-ci`), plus domain-specific inputs/outputs.

## Step 2 — Scaffold Deterministically
```bash
python -B engine/scaffold_skill.py \
  --name <skill-name> \
  --title "<Skill Title>" \
  --tagline "<One-line value proposition>" \
  --pattern cohesive|os \
  --surface local|web|both \
  --agents all|claude,antigravity,cursor,codex,gemini,copilot \
  --hub "<Hub Name>" \
  [--with-evals] [--with-ci] \
  --author "Ayan Khan" \
  --github ayaankhan18 \
  --out <target-dir>
```

## Step 3 — Author Real Domain Craft (Zero Boilerplate)
1. Author `skills/<skill-name>/SKILL.md` (lean router < 90 lines, single-line YAML `description:` with `"Use when... Do NOT use..."`, `0%` overlap with root `SKILL.md`).
2. Replace starter workflows, references, schemas, and `skills/<skill-name>/evals/evals.json` (if `--with-evals`) with genuine domain SOPs and scripts.
3. Enforce [../references/environment-aware-refs.md](../references/environment-aware-refs.md) for reference handling and never hardcode unrelated personal repository names.

## Step 4 — Handoff to Docs, Evals & Checkpoint 2 Audit
- **When chained (`skill-interact`):** Save/update `skill-spec.json` and pass the built repository to `skill-docs` (flagship README + Mermaid docs + dual licensing), `skill-evals`, and `skill-audit` (Checkpoint 2 harsh audit + crash test + optional live Readme Studio MCP diff).
- **When standalone:** Verify Python syntax (`self_heal.py`), present a clean File Architecture Map, and note optional next steps (`skill-docs`, `skill-audit`, `skill-packager`).
