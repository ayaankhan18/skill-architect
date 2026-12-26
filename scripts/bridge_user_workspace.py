#!/usr/bin/env python3
"""
bridge_user_workspace.py — Dual-Plane Hub Bridge for skill-architect

Manages Plane 2 (~/Downloads/Skill Architect User/skill-architect/) for LOCAL coding agents:
  - init / sync   Scaffold & refresh ~/Downloads/Skill Architect User/index.md + skill-architect/index.md
  - status        Inspect Dual-Plane readiness
  - scan          Read-only scan of reference/ (ALWAYS confirm with user before binding)
  - save-ref      Save chat-attached briefs or reference docs into reference/<kind>/
  - get-path      Print resolved path for hub | root | reference | outputs
"""

import argparse
import os
import re
import shutil
import sys
from datetime import datetime, timezone

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUB_DIR = os.path.expanduser("~/Downloads/Skill Architect User")
SKILL_NAME = "skill-architect"
SKILL_WS = os.path.join(HUB_DIR, SKILL_NAME)
SUBDIRS = ("reference", "outputs")
REF_KINDS = ("briefs", "examples", "audits")


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", (value or "").strip().lower()).strip("-")
    return slug or "default"


def init_user_workspace(hub_dir: str = HUB_DIR) -> list:
    created = []
    skill_ws = os.path.join(hub_dir, SKILL_NAME)
    os.makedirs(skill_ws, exist_ok=True)
    for sub in SUBDIRS:
        p = os.path.join(skill_ws, sub)
        if not os.path.exists(p):
            os.makedirs(p, exist_ok=True)
            created.append(f"{SKILL_NAME}/{sub}")
    return created


def sync_user_workspace(hub_dir: str = HUB_DIR) -> tuple:
    init_user_workspace(hub_dir)
    skill_ws = os.path.join(hub_dir, SKILL_NAME)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    skill_lines = [
        "# 🏗️ skill-architect — Mission Control Dashboard (`index.md`)",
        "",
        f"> **Updated:** {now} | **Parent Hub:** [Skill Architect User](../index.md)",
        "",
        "| Folder | Purpose |",
        "|---|---|",
        "| `reference/` | Skill briefs (`briefs/`), reference specs (`examples/`), and audit snapshots (`audits/`) |",
        "| `outputs/` | Generated skill plans (`plans/`), architecture maps, audit reports (`audits/`), and verified archives (`packages/`) |",
        "",
    ]
    skill_idx = os.path.join(skill_ws, "index.md")
    with open(skill_idx, "w", encoding="utf-8") as f:
        f.write("\n".join(skill_lines))

    skill_dirs = sorted(
        d for d in os.listdir(hub_dir)
        if os.path.isdir(os.path.join(hub_dir, d)) and not d.startswith(".")
    )
    hub_lines = [
        "# 🏗️ Skill Architect User — Unified Hub (`index.md`)",
        "",
        f"> **Updated:** {now} | **Workspaces:** {len(skill_dirs)}",
        "",
        "| Workspace | Dashboard |",
        "|---|---|",
    ] + [f"| **`{d}/`** | [`{d}/index.md`]({d}/index.md) |" for d in skill_dirs] + [""]
    hub_idx = os.path.join(hub_dir, "index.md")
    with open(hub_idx, "w", encoding="utf-8") as f:
        f.write("\n".join(hub_lines))
    return hub_idx, skill_idx


def cmd_scan(project: str = None) -> int:
    ref_root = os.path.join(SKILL_WS, "reference")
    scan_dir = os.path.join(ref_root, slugify(project)) if project else ref_root
    print("=" * 64)
    print(f"  SKILL-ARCHITECT — REFERENCE DROPZONE SCAN ({project or 'all'})")
    print("=" * 64)
    print(f"• Folder : {scan_dir}")
    if not os.path.exists(scan_dir):
        print("• Status : EMPTY (ask the user in chat for skill briefs or specs)")
        print("=" * 64)
        return 0
    found = [
        os.path.relpath(os.path.join(dp, f), scan_dir).replace("\\", "/")
        for dp, dn, fn in os.walk(scan_dir)
        for f in sorted(fn)
        if not f.startswith(".") and f.lower() not in ("thumbs.db", "desktop.ini")
    ]
    if not found:
        print("• Status : EMPTY (0 files)")
    else:
        print(f"• Found  : {len(found)} file(s)")
        for item in found:
            print(f"    - {item}")
        print('• ACTION : DO NOT AUTO-BIND. Ask the user: "I see these files in your reference folder — should I use them for this run, or would you like to provide different files?"')
    print("=" * 64)
    return 0


def cmd_save_ref(src_file: str, kind: str, project: str = "default") -> int:
    if not os.path.isfile(src_file):
        print(f"[ERROR] Source file not found: {src_file}")
        return 1
    dest_dir = os.path.join(SKILL_WS, "reference", slugify(project), kind)
    os.makedirs(dest_dir, exist_ok=True)
    dest_path = os.path.join(dest_dir, os.path.basename(src_file))
    shutil.copy2(src_file, dest_path)
    print(f"[OK] Saved reference ({kind}) -> {dest_path}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Dual-Plane User Hub Bridge for skill-architect")
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("init")
    sub.add_parser("sync")
    sub.add_parser("status")
    ps = sub.add_parser("scan")
    ps.add_argument("--project")
    psr = sub.add_parser("save-ref")
    psr.add_argument("--file", required=True)
    psr.add_argument("--kind", required=True, choices=REF_KINDS)
    psr.add_argument("--project", default="default")
    pp = sub.add_parser("get-path")
    pp.add_argument("kind", choices=("hub", "root", "reference", "outputs"))
    args = ap.parse_args()

    if args.command in ("init", "sync"):
        hub_idx, skill_idx = sync_user_workspace()
        print(f"[OK] Synced: {hub_idx} & {skill_idx}")
        return 0
    if args.command == "status":
        print(f"Plane 1: {BASE_DIR} | Plane 2: {SKILL_WS} ({'READY' if os.path.isdir(SKILL_WS) else 'NOT INITIALIZED'})")
        return 0
    if args.command == "scan":
        return cmd_scan(args.project)
    if args.command == "save-ref":
        return cmd_save_ref(args.file, args.kind, args.project)
    if args.command == "get-path":
        print(HUB_DIR if args.kind == "hub" else (SKILL_WS if args.kind == "root" else os.path.join(SKILL_WS, args.kind)))
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
