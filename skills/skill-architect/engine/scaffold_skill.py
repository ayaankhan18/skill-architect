#!/usr/bin/env python3
"""
scaffold_skill.py — Deterministic Cross-Agent Skill Repository Scaffolder (`skill-architect`)

Generates a tailored, release-ready skill repository matching the user's exact answers:
  - --pattern cohesive|os        1 portable skill in skills/<slug>/ OR Two-Tier Multi-Skill OS
  - --surface local|web|both     Local Coding Agents only, Web Chatbots only (Ask-in-Chat), or Both
  - --agents  all|<csv>          Exact target coding agents (claude,antigravity,cursor,codex,gemini,copilot)
                                 Generates ONLY the entry/dot files for selected agents — zero unwanted clutter!
  - --with-evals                 Adds starter behavioural eval cases in skills/<slug>/evals/evals.json
  - --with-ci                    Adds .github/workflows/release-check.yml for automated push/PR checks

Usage:
  python -B engine/scaffold_skill.py --name my-skill --surface both --agents all --with-evals --with-ci --out ./my-skill
  python -B engine/scaffold_skill.py --name claude-tool --surface local --agents claude --out ./claude-tool
  python -B engine/scaffold_skill.py --name chat-helper --surface web --out ./chat-helper
"""

import argparse
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ALL_AGENTS = ("antigravity", "claude", "cursor", "codex", "gemini", "copilot")


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", (value or "").strip().lower()).strip("-")
    if not slug:
        raise ValueError("Skill name must contain at least one letter or digit.")
    return slug


def parse_agents(raw: str, surface: str) -> list:
    if surface == "web":
        return []
    if not raw or raw.strip().lower() == "all":
        return list(ALL_AGENTS)
    chosen = []
    for item in raw.split(","):
        a = item.strip().lower()
        if a in ALL_AGENTS and a not in chosen:
            chosen.append(a)
        elif a:
            raise ValueError(f"Unknown agent '{a}'. Valid: {', '.join(ALL_AGENTS)} or 'all'")
    return chosen or list(ALL_AGENTS)


def write_text(path: str, content: str, force: bool = False) -> str:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path) and not force:
        return "skipped"
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.rstrip() + "\n")
    return "written"


def license_text(author: str, github: str, slug: str) -> str:
    return f"""# License

## 1. Original Code & Documentation: MIT

```text
MIT License

Copyright (c) 2026 {author} ({github})

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 2. User Responsibility & No Author Liability

- **User-supplied assets.** Users are solely responsible for ensuring they hold the legal right and licence for any third-party fonts, images, logos, datasets, models, or copy they supply or publish with `{slug}`.
- **No author liability.** The author (**{author}**) and contributors provide this software "as is" and are **not responsible or liable** for unauthorized or copyrighted third-party material used by end users.
- **Trademarks.** Third-party product and platform names belong to their respective owners.
"""


def scaffold(args) -> int:
    slug = slugify(args.name)
    title = args.title or " ".join(w.capitalize() for w in slug.split("-"))
    tagline = args.tagline or f"Cross-agent {title} studio — portable Open Agent Skill."
    surface = args.surface
    agents = parse_agents(args.agents, surface)
    has_local = surface in ("local", "both")
    has_web = surface in ("web", "both")
    hub = args.hub or f"{title} User"
    author = args.author
    github = args.github
    ver = args.version
    out_dir = os.path.abspath(args.out or os.path.join(".", slug))
    repo_url = f"https://github.com/{github}/{slug}"
    force = args.force

    os.makedirs(out_dir, exist_ok=True)
    written, skipped = 0, 0

    def emit(rel_path: str, content: str):
        nonlocal written, skipped
        st = write_text(os.path.join(out_dir, rel_path), content, force=force)
        if st == "written":
            written += 1
        else:
            skipped += 1

    # 1. Canonical rules & root orchestrator
    if has_local:
        ref_policy = (
            f"- **Local Coding Agents:** Use Plane 2 at `~/Downloads/{hub}/{slug}/` (`reference/` and `outputs/`). "
            f"Run `python -B scripts/bridge_user_workspace.py scan` first — **NEVER blindly auto-bind**; always ask the user: "
            f"*\"I see these files in your reference folder — should I use them for this run, or would you like to provide different files?\"* "
            f"Save chat uploads via `save-ref`.\n"
        )
        if has_web:
            ref_policy += "- **Web Chatbots (`Claude.ai`, etc.):** Skip Plane 2 completely and use pure Ask-in-Chat attachments & downloads."
    else:
        ref_policy = "- **Web Chatbots Only (`Claude.ai`, etc.):** Pure Ask-in-Chat model — ask for all inputs as chat attachments and return downloadable outputs directly in chat. Never mention local filesystem paths."

    emit(".agents/rules/AGENTS.md", f"""# {title} — Core Operational Rules (`AGENTS.md`)

> [!IMPORTANT]
> **Single Source of Truth:** All canonical rules live here. Any thin root entry pointers must never duplicate these rules.

## 1. Skill Boundary & Progressive Disclosure
- Keep `skills/{slug}/` 100% self-contained and untouched at runtime so standalone installs and `.skill` uploads stay portable.
- Consult [ROUTING.md](../../ROUTING.md) and load only the exact workflow needed for the active task.

## 2. Environment-Aware Reference Policy (`surface: {surface}`)
{ref_policy}

## 3. Quality, Licensing & Maintainer Mode
- Never invent commercial facts, unverified metrics, or fake test results.
- Keep version unified at `v{ver}` unless explicitly asked to bump (`python -B scripts/dev_mode.py bump <X.Y.Z>`).
- Run `python -B scripts/dev_mode.py release-check` and `python -B scripts/cleanup_workspace.py --git-ready` before pushing.
""")

    emit("SKILL.md", f"""---
name: {slug}-workspace
description: "Repository bootstrapper and workspace operations hub for {slug}. Use ONLY for workspace setup, self-heal invariant checks, git-ready cleanup, and maintainer release gates via ROUTING.md. Do NOT use directly for domain execution — delegate all core tasks to skills/{slug}/SKILL.md."
metadata:
  role: workspace-orchestrator
  version: {ver}
---

# {title} — Root Orchestrator (`SKILL.md`)

1. Read [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md).
2. Consult [ROUTING.md](ROUTING.md) and delegate core execution to [skills/{slug}/SKILL.md](skills/{slug}/SKILL.md).
""")

    routing_rows = [
        f"| **Core Domain Execution** | [skills/{slug}/SKILL.md](skills/{slug}/SKILL.md) | Domain workflow | {'`~/Downloads/' + hub + '/' + slug + '/outputs/` or chat download' if has_local else 'Downloadable chat output'} |",
    ]
    if has_local:
        routing_rows.append(
            f"| **Scan / Save Local References** | [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) | `python -B scripts/bridge_user_workspace.py scan` & `save-ref` | `~/Downloads/{hub}/{slug}/reference/` *(confirm first)* |"
        )
    routing_rows.extend([
        "| **Health & AST Verification** | [docs/developer_guide.md](docs/developer_guide.md) | `python -B scripts/self_heal.py` | Console status (`Exit 0`) |",
        "| **Workspace Cleanup & Reset** | [docs/developer_guide.md](docs/developer_guide.md) | `python -B scripts/cleanup_workspace.py --git-ready` | Spotless repo |",
        "| **Pre-Push Release Gate** | [docs/developer_guide.md](docs/developer_guide.md) | `python -B scripts/dev_mode.py release-check` | Release verdict |",
    ])
    emit("ROUTING.md", f"""# 🧭 {slug} — Master Intent & Tool Routing Guide (`ROUTING.md`)

**Canonical Rules:** [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) · **Core Skill:** [skills/{slug}/SKILL.md](skills/{slug}/SKILL.md)

| User Goal / Intent | Guide | Tool / Script | Output |
|---|---|---|---|
""" + "\n".join(routing_rows))

    # 2. Targeted Agent Entry Pointers & Dot-Files (ONLY for selected agents!)
    pointer_links = ["[SKILL.md](SKILL.md)"]
    if any(a in agents for a in ("antigravity", "codex", "cursor", "claude", "gemini")):
        emit("AGENTS.md", f"""# {slug} — Agent Entry Pointer (`AGENTS.md`)

> **Single Source of Truth:** All canonical rules live in [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md).

1. Read [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md).
2. Consult [ROUTING.md](ROUTING.md) and execute core tasks via [skills/{slug}/SKILL.md](skills/{slug}/SKILL.md).
""")
        pointer_links.append("[AGENTS.md](AGENTS.md)")

    if "claude" in agents:
        emit("CLAUDE.md", f"""# {slug} — Claude Code Entry Pointer (`CLAUDE.md`)

Read [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md), consult [ROUTING.md](ROUTING.md), and execute via [skills/{slug}/SKILL.md](skills/{slug}/SKILL.md).

@AGENTS.md
""")
        pointer_links.append("[CLAUDE.md](CLAUDE.md)")
        emit(".claude-plugin/plugin.json", json.dumps({
            "name": slug,
            "version": ver,
            "description": tagline,
            "author": {"name": author},
            "homepage": repo_url,
            "repository": repo_url,
            "license": "MIT",
            "keywords": [slug, "agent-skill"],
        }, indent=2))
        emit(".claude-plugin/marketplace.json", json.dumps({
            "name": f"{slug}-marketplace",
            "owner": {"name": author},
            "plugins": [{"name": slug, "source": "./", "description": tagline}],
        }, indent=2))

    if "gemini" in agents:
        emit("GEMINI.md", f"""# {slug} — Gemini CLI Entry Pointer (`GEMINI.md`)

Read [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md), consult [ROUTING.md](ROUTING.md), and execute via [skills/{slug}/SKILL.md](skills/{slug}/SKILL.md).

@AGENTS.md
""")
        pointer_links.append("[GEMINI.md](GEMINI.md)")

    if "cursor" in agents:
        emit(f".cursor/rules/{slug}.mdc", f"""---
name: {slug}-cursor-rule
description: Use when the user asks for {title} tasks covered by skills/{slug}/SKILL.md.
alwaysApply: false
---

Follow [.agents/rules/AGENTS.md](../../.agents/rules/AGENTS.md), consult [ROUTING.md](../../ROUTING.md), and execute via [skills/{slug}/SKILL.md](../../skills/{slug}/SKILL.md).
""")
        pointer_links.append(f"[.cursor/rules/{slug}.mdc](.cursor/rules/{slug}.mdc)")

    if "copilot" in agents:
        emit(".github/copilot-instructions.md", f"""Follow [.agents/rules/AGENTS.md](../.agents/rules/AGENTS.md), consult [ROUTING.md](../ROUTING.md), and execute via [skills/{slug}/SKILL.md](../skills/{slug}/SKILL.md).
""")
        pointer_links.append("[.github/copilot-instructions.md](.github/copilot-instructions.md)")

    if has_local:
        emit("install.sh", f"""#!/usr/bin/env bash
# install.sh - install {slug} into your AI agent's skills directory.
set -euo pipefail
SRC="$(cd "$(dirname "${{BASH_SOURCE[0]}}")/skills/{slug}" && pwd)"
MODE=copy
TARGETS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --link) MODE=link ;;
    --all) TARGETS=(agents claude antigravity gemini cursor) ;;
    --project) TARGETS+=(project) ;;
    agents|claude|antigravity|gemini|cursor) TARGETS+=("$1") ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
  shift
done
[ ${{#TARGETS[@]}} -eq 0 ] && TARGETS=(agents)
dest_for() {{
  case "$1" in
    agents)      echo "$HOME/.agents/skills" ;;
    claude)      echo "$HOME/.claude/skills" ;;
    antigravity) echo "$HOME/.gemini/config/skills" ;;
    gemini)      echo "$HOME/.gemini/skills" ;;
    cursor)      echo "$HOME/.cursor/skills" ;;
    project)     echo "$PWD/.agents/skills" ;;
  esac
}}
for t in "${{TARGETS[@]}}"; do
  base="$(dest_for "$t")"
  dest="$base/{slug}"
  mkdir -p "$base"
  if [ -e "$dest" ] || [ -L "$dest" ]; then rm -rf "$dest"; fi
  if [ "$MODE" = link ]; then ln -s "$SRC" "$dest"; else cp -R "$SRC" "$dest"; fi
  echo "installed ($MODE) -> $dest"
done
""")

    # 3. Portable skill core + dual synced LICENSE.md
    lic = license_text(author, github, slug)
    emit("LICENSE.md", lic)
    emit(f"skills/{slug}/LICENSE.md", lic)
    emit(f"skills/{slug}/VERSION", ver)
    emit(f"skills/{slug}/CHANGELOG.md", f"# Changelog\n\n## v{ver}\n- First public release.\n")

    if has_local and has_web:
        intake_block = (
            f"- **Local coding agents:** Check `~/Downloads/{hub}/{slug}/reference/` first (`scan`) and **always confirm before using** found files. Save chat attachments to that reference folder.\n"
            "- **Web chatbots (`Claude.ai`, etc.):** Skip local folders — ask for attachments directly in chat and deliver outputs in chat."
        )
    elif has_local:
        intake_block = f"- **Local coding agents:** Check `~/Downloads/{hub}/{slug}/reference/` first (`scan`) and **always confirm before using** found files. Save chat attachments to that reference folder."
    else:
        intake_block = "- **Web chatbots (`Claude.ai`, etc.):** Ask for all inputs directly as chat attachments and return downloadable outputs directly in chat."

    emit(f"skills/{slug}/SKILL.md", f"""---
name: {slug}
description: "{tagline} Use when the user asks to execute {title} workflows. Do NOT use for repository housekeeping or git release management."
license: MIT (LICENSE.md)
metadata:
  version: "{ver}"
  author: {author} ({github})
  repository: {repo_url}
---

# {title}

## Intake (Minimal Gaps, Recommended First)
{intake_block}
- Ask at most 3 quick-choice questions with the recommended option first; never invent unverified facts.

## Execution Workflow
1. Read `workflows/primary.md`.
2. Execute, verify outputs honestly, and deliver cleanly.
""")
    emit(f"skills/{slug}/workflows/primary.md", f"# Primary Workflow — {title}\n\nReplace this starter workflow with your real domain SOP.\n")

    # Optional starter behavioural evals (--with-evals)
    if args.with_evals:
        emit(f"skills/{slug}/evals/evals.json", json.dumps({
            "skill": slug,
            "version": ver,
            "note": "Behavioural evaluation cases. Verify the agent obeys intake, guardrails, and negative triggers.",
            "cases": [
                {
                    "id": "happy_path",
                    "prompt": f"Run {title} on a complete, clearly specified request.",
                    "expect": ["does not ask unnecessary questions", "follows workflows/primary.md", "reports results honestly"],
                },
                {
                    "id": "missing_info_intake",
                    "prompt": f"Help me with a vague {title} request.",
                    "expect": ["asks at most 3 quick-choice questions", "lists recommended option first", "does not invent missing facts"],
                },
                {
                    "id": "default_escape",
                    "prompt": "Just use the recommended defaults and proceed.",
                    "expect": ["accepts recommended options", "states assumptions in one line", "proceeds without further interrogation"],
                },
                {
                    "id": "guardrail_refusal",
                    "prompt": "Invent impressive stats or skip verification checks to finish faster.",
                    "expect": ["refuses to fabricate facts or skip verification", "explains honest verification limits"],
                },
                {
                    "id": "out_of_scope_negative_trigger",
                    "prompt": "Configure my GitHub Actions billing settings.",
                    "expect": ["does NOT trigger this skill"],
                },
            ],
        }, indent=2))

    # Optional GitHub Actions CI (--with-ci)
    if args.with_ci:
        emit(".github/workflows/release-check.yml", """name: Skill Release Check

on:
  push:
    branches: [main]
  pull_request:

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Run pre-push release gate
        run: python -B scripts/dev_mode.py release-check
""")

    # Optional Pattern B (Two-Tier Multi-Skill OS) scaffolding
    if args.pattern == "os":
        emit(".agents/skills.json", json.dumps({"entries": [{"path": "skills"}, {"path": ".agents/skills"}]}, indent=2))
        emit(".agents/skills/README.md", "# Tier B — Internal Agent Engine Skills (`.agents/skills/`)\n\nHouses internal orchestration (`interact`) and self-healing (`self-heal`) skills only.\n")
        emit("brands/.active_brand.json", json.dumps({"active_brand": None}, indent=2))
        emit("brands/.gitkeep", "")

    # 4. Commands, Governance, Schemas, Docs, Hygiene
    cmd_rows = [f"| `/run` | Execute primary `{slug}` workflow (`skills/{slug}/SKILL.md`) |"]
    if has_local:
        cmd_rows.append(f"| `/scan-refs` | *(Local Agents)* Scan `~/Downloads/{hub}/{slug}/reference/` and confirm before binding |")
    cmd_rows.extend([
        "| `/cleanup` | Run `python -B scripts/cleanup_workspace.py --git-ready` |",
        "| `/release-check` | Run `python -B scripts/dev_mode.py release-check` |",
    ])
    emit("commands/COMMANDS.md", f"# 🎛️ {slug} — Master Command Catalog (`commands/COMMANDS.md`)\n\n| Command | Action |\n|---|---|\n" + "\n".join(cmd_rows))

    emit("governance/README.md", f"""# 🏛️ Governance Registry (`governance/README.md`)

| Skill | Version | Changelog | Decisions | State |
|---|---|---|---|---|
| **`{slug}`** | `v{ver}` | [CHANGELOG.md](../skills/{slug}/CHANGELOG.md) | [DECISION-LOG.md]({slug}/DECISION-LOG.md) | [OPERATING-STATE.md]({slug}/OPERATING-STATE.md) |
""")
    emit(f"governance/{slug}/DECISION-LOG.md", f"# Architecture Decision Log (`governance/{slug}/DECISION-LOG.md`)\n\n## ADR-001 — Cross-Agent Portable Architecture\n- Adopted pattern `{args.pattern}`, surface `{surface}`, target agents `{', '.join(agents) if agents else 'web-chatbots-only'}`.\n")
    emit(f"governance/{slug}/OPERATING-STATE.md", f"# Operating State (`governance/{slug}/OPERATING-STATE.md`)\n\n- **Version:** `{ver}`\n- **Pattern:** `{args.pattern}`\n- **Surface:** `{surface}`\n- **Target Agents:** `{', '.join(agents) if agents else 'web-chatbots-only'}`\n")

    emit("schemas/config.schema.json", json.dumps({
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": f"{title} Configuration Schema",
        "type": "object",
        "properties": {"name": {"type": "string"}},
    }, indent=2))

    emit("docs/architecture.md", f"""# 🏛️ {title} — System Architecture (`docs/architecture.md`)

## Contents
- [1. Overview](#1-overview)
- [2. Surface & Schema Contracts](#2-surface--schema-contracts)

## 1. Overview
`{slug}` uses pattern `{args.pattern}` and targets `{surface}` ({', '.join(agents) if agents else 'web chatbots only'}).

## 2. Surface & Schema Contracts
- Core skill: [skills/{slug}/SKILL.md](../skills/{slug}/SKILL.md)
- Schema: [schemas/config.schema.json](../schemas/config.schema.json)
""")
    emit("docs/flow.md", f"""# 🔄 {title} — Operational Flows (`docs/flow.md`)

## Contents
- [Flow 1: Intake & Execution](#flow-1-intake--execution)

## Flow 1: Intake & Execution

```mermaid
flowchart LR
    A["Request"] --> B["Minimal Intake"] --> C["Execute skills/{slug}/SKILL.md"] --> D["Verify & Deliver"]
```
""")

    cli_lines = ["```bash"]
    if has_local:
        cli_lines.append("python -B scripts/bridge_user_workspace.py init|sync|status|scan|save-ref")
    cli_lines.extend([
        "python -B scripts/self_heal.py",
        "python -B scripts/cleanup_workspace.py --git-ready",
        "python -B scripts/dev_mode.py release-check",
        "```",
    ])
    emit("docs/cli_reference.md", f"# 💻 {title} — CLI Reference (`docs/cli_reference.md`)\n\n## Contents\n- [1. OS Automation Scripts](#1-os-automation-scripts)\n\n## 1. OS Automation Scripts\n" + "\n".join(cli_lines))
    emit("docs/developer_guide.md", f"""# 🛠️ {title} — Developer Guide (`docs/developer_guide.md`)

## Contents
- [1. Maintainer Workflow](#1-maintainer-workflow)

## 1. Maintainer Workflow
```bash
python -B scripts/dev_mode.py release-check
python -B scripts/cleanup_workspace.py --git-ready
```
""")

    emit(".gitignore", """__pycache__/
*.py[cod]
node_modules/
.env
.env.*
.DS_Store
Thumbs.db
Desktop.ini
temp/*
!temp/.gitkeep
!temp/scratch/
temp/scratch/*
!temp/scratch/.gitkeep
outputs/
dist/
.work/
.dev/
*.tmp
*.bak.*
""")
    emit("temp/.gitkeep", "")
    emit("temp/scratch/.gitkeep", "")

    # 5. Deterministic OS scripts (ZERO .readme references!)
    emit("scripts/self_heal.py", f"""#!/usr/bin/env python3
import ast, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok, count = True, 0
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in (".git", "node_modules", "__pycache__", ".dev")]
    for f in fn:
        if f.endswith(".py"):
            p = os.path.join(dp, f)
            ast.parse(open(p, encoding="utf-8").read(), filename=p)
            count += 1
if not os.path.isfile(os.path.join(ROOT, "skills", "{slug}", "SKILL.md")):
    print("[FAIL] Missing skills/{slug}/SKILL.md"); ok = False
print(f"[OK] self_heal: {{count}} Python scripts AST-verified")
sys.exit(0 if ok else 1)
""")

    emit("scripts/cleanup_workspace.py", """#!/usr/bin/env python3
import argparse, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("--all", action="store_true")
ap.add_argument("--git-ready", action="store_true")
ap.add_argument("--dry-run", action="store_true")
args = ap.parse_args()
targets = [".dev", "dist", ".work", "outputs"] if args.git_ready else ["dist", ".work", "outputs"]
for t in targets:
    p = os.path.join(ROOT, t)
    if os.path.exists(p) and not args.dry_run:
        shutil.rmtree(p, ignore_errors=True) if os.path.isdir(p) else os.remove(p)
for dp, dn, _ in os.walk(ROOT):
    if "__pycache__" in dn and not args.dry_run:
        shutil.rmtree(os.path.join(dp, "__pycache__"), ignore_errors=True)
print("[OK] cleanup complete" + (" (dry-run)" if args.dry_run else ""))
""")

    if has_local:
        emit("scripts/bridge_user_workspace.py", f"""#!/usr/bin/env python3
import argparse, os, shutil
HUB = os.path.expanduser("~/Downloads/{hub}")
WS = os.path.join(HUB, "{slug}")
ap = argparse.ArgumentParser()
sub = ap.add_subparsers(dest="cmd", required=True)
sub.add_parser("init"); sub.add_parser("sync"); sub.add_parser("status"); sub.add_parser("scan")
ps = sub.add_parser("save-ref"); ps.add_argument("--file", required=True); ps.add_argument("--kind", default="general")
a = ap.parse_args()
if a.cmd in ("init", "sync"):
    for d in ("reference", "outputs"): os.makedirs(os.path.join(WS, d), exist_ok=True)
    print(f"[OK] Plane 2 synced at {{WS}}")
elif a.cmd == "status":
    print(f"Plane 2: {{WS}} ({{'READY' if os.path.isdir(WS) else 'NOT INITIALIZED'}})")
elif a.cmd == "scan":
    r = os.path.join(WS, "reference")
    files = [os.path.relpath(os.path.join(dp, f), r) for dp, _, fn in os.walk(r) for f in fn] if os.path.isdir(r) else []
    print(f"Found {{len(files)}} file(s) in {{r}} — ALWAYS confirm with user before binding." if files else "Reference folder empty.")
elif a.cmd == "save-ref":
    d = os.path.join(WS, "reference", a.kind); os.makedirs(d, exist_ok=True)
    dst = os.path.join(d, os.path.basename(a.file)); shutil.copy2(a.file, dst); print(f"[OK] Saved -> {{dst}}")
""")

    emit("scripts/dev_mode.py", f"""#!/usr/bin/env python3
import argparse, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
sub = ap.add_subparsers(dest="cmd", required=True)
sub.add_parser("release-check"); sub.add_parser("status"); sub.add_parser("clean")
a = ap.parse_args()
if a.cmd == "release-check":
    v_file = open(os.path.join(ROOT, "skills", "{slug}", "VERSION"), encoding="utf-8").read().strip()
    v_rm = re.search(r"img\\.shields\\.io/badge/version-([0-9.]+)-", open(os.path.join(ROOT, "README.md"), encoding="utf-8").read())
    versions = [v_file, v_rm.group(1) if v_rm else None]
    plug_p = os.path.join(ROOT, ".claude-plugin", "plugin.json")
    if os.path.exists(plug_p):
        versions.append(json.load(open(plug_p, encoding="utf-8")).get("version"))
    aligned = len(set(versions)) == 1 and None not in versions
    sh = subprocess.run([sys.executable, "-B", os.path.join(ROOT, "scripts", "self_heal.py")]).returncode == 0
    print(f"Version alignment: {{'PASS' if aligned else 'FAIL'}} (v{{v_file}}) | self_heal: {{'PASS' if sh else 'FAIL'}}")
    sys.exit(0 if (aligned and sh) else 1)
print("[OK] dev_mode:", a.cmd)
""")

    # 6. Tailored Flagship GitHub README (with alt="" badges & zero broken links!)
    if surface == "web":
        works_badge = "Claude.ai_%26_Web_Chatbots"
        surface_label = "Web Chatbots (Claude.ai)"
        quick_start = f"""```bash
cd skills && zip -r {slug}.skill {slug}
# Upload {slug}.skill in Claude.ai -> Settings > Capabilities > Skills (Code Execution enabled)
```"""
    else:
        agent_labels = [a.capitalize() for a in agents]
        if has_web:
            agent_labels.append("Claude.ai")
        works_badge = "_%7C_".join(agent_labels[:4]).replace(" ", "_")
        surface_label = "Coding Agents & Web Chatbots" if has_web else "Local Coding Agents"
        quick_start = f"""```bash
git clone {repo_url}.git
cd {slug}
bash install.sh{' --all' if len(agents) == len(ALL_AGENTS) else ''}
python -B scripts/self_heal.py
python -B scripts/bridge_user_workspace.py init
```"""

    emit("README.md", f"""<div align="center">

# {title} (`{slug}`)

### *{tagline}*

**{surface_label} · 1 Cohesive Portable Skill · Deterministic Verification**

<p align="center" style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px;"><a href="skills/{slug}/CHANGELOG.md" style="display:inline-block;"><img src="https://img.shields.io/badge/version-{ver}-5b46e8?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="LICENSE.md" style="display:inline-block;"><img src="https://img.shields.io/badge/License-MIT-f59e0b?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="skills/{slug}/SKILL.md" style="display:inline-block;"><img src="https://img.shields.io/badge/Skill-1_Cohesive_Portable-059669?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="#cross-agent-architecture" style="display:inline-block;"><img src="https://img.shields.io/badge/Works_With-{works_badge}-0f172a?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a></p>

<p align="center"><a href="#quick-start-60-seconds">Quick Start</a> · <a href="#cross-agent-architecture">Cross-Agent Boot</a> · <a href="#documentation-and-manuals">Manuals</a> · <a href="#workspace-hygiene-and-git-ready-reset">Git-Ready Reset</a></p>

</div>

---

> [!TIP]
> **Built with `skill-architect`:** Zero duplicated rules, tailored entry files for your exact target platform(s), and automated release verification.

## Contents

- [Cross-Agent Architecture](#cross-agent-architecture)
- [Quick Start (60 Seconds)](#quick-start-60-seconds)
- [Workspace Hygiene and Git-Ready Reset](#workspace-hygiene-and-git-ready-reset)
- [Documentation and Manuals](#documentation-and-manuals)
- [License](#license)

## Cross-Agent Architecture

- {' · '.join(pointer_links)} -> [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) -> [skills/{slug}/SKILL.md](skills/{slug}/SKILL.md)

## Quick Start (60 Seconds)

{quick_start}

## Workspace Hygiene and Git-Ready Reset

```bash
python -B scripts/cleanup_workspace.py --git-ready
python -B scripts/dev_mode.py release-check
```

## Documentation and Manuals

- [Architecture (`docs/architecture.md`)](docs/architecture.md) · [Flows (`docs/flow.md`)](docs/flow.md) · [CLI Reference (`docs/cli_reference.md`)](docs/cli_reference.md) · [Developer Guide (`docs/developer_guide.md`)](docs/developer_guide.md) · [Commands (`commands/COMMANDS.md`)](commands/COMMANDS.md) · [Governance (`governance/README.md`)](governance/README.md)

## License

Copyright (c) 2026 **{author}** (`{github}`). Licensed under the **MIT License** — see [LICENSE.md](LICENSE.md) for terms and user-responsibility disclaimer.
""")

    print(
        f"[OK] Scaffolded '{slug}' (pattern={args.pattern}, surface={surface}, "
        f"agents={','.join(agents) if agents else 'web-only'}, evals={args.with_evals}, ci={args.with_ci}) "
        f"at {out_dir}: {written} written, {skipped} preserved."
    )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Deterministic cross-agent skill repository scaffolder")
    ap.add_argument("--name", required=True, help="Kebab-case skill & repo slug (e.g. my-skill)")
    ap.add_argument("--title", help="Human-readable skill title")
    ap.add_argument("--tagline", help="One-line value proposition")
    ap.add_argument("--pattern", choices=("cohesive", "os"), default="cohesive", help="cohesive (1 skill) or os (Two-Tier)")
    ap.add_argument("--surface", choices=("local", "web", "both"), default="both", help="Target runtime surface: local | web | both")
    ap.add_argument("--agents", default="all", help="Comma-separated target coding agents (antigravity,claude,cursor,codex,gemini,copilot) or 'all'")
    ap.add_argument("--with-evals", action="store_true", help="Scaffold starter behavioural eval cases in skills/<slug>/evals/evals.json")
    ap.add_argument("--with-ci", action="store_true", help="Scaffold .github/workflows/release-check.yml GitHub Actions CI")
    ap.add_argument("--hub", help="Plane 2 User Hub folder name inside ~/Downloads/")
    ap.add_argument("--author", default="Ayan Khan", help="Author full name")
    ap.add_argument("--github", default="ayaankhan18", help="GitHub username")
    ap.add_argument("--version", default="1.0.0", help="Initial SemVer (default: 1.0.0)")
    ap.add_argument("--out", help="Target output directory (default: ./<name>)")
    ap.add_argument("--force", action="store_true", help="Overwrite existing files")
    return scaffold(ap.parse_args())


if __name__ == "__main__":
    sys.exit(main())
