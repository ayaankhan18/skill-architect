#!/usr/bin/env python3
"""
cleanup_workspace.py — Single-Command Production Reset & Git-Ready Purge for skill-architect
"""

import argparse
import os
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_WS = os.path.expanduser("~/Downloads/Skill Architect User/skill-architect")


def _rm(path: str, dry_run: bool) -> bool:
    if not os.path.exists(path):
        return False
    if not dry_run:
        shutil.rmtree(path, ignore_errors=True) if os.path.isdir(path) else os.remove(path)
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description="Production reset & git-ready cleaner for skill-architect")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--git-ready", action="store_true")
    ap.add_argument("--keep-user-files", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not args.all and not args.git_ready and not args.dry_run:
        print("Usage: python -B scripts/cleanup_workspace.py --all [--keep-user-files] [--git-ready] [--dry-run]")
        return 0

    print("=" * 68)
    print("  SKILL-ARCHITECT — WORKSPACE PURGE ENGINE" + (" [DRY RUN]" if args.dry_run else ""))
    print("=" * 68)

    for rel in ("inbox", "dist", "outputs", ".work"):
        if _rm(os.path.join(BASE_DIR, rel), args.dry_run):
            print(f"• Stray / Build Folder : {'found' if args.dry_run else 'purged'} {rel}")

    scratch = os.path.join(BASE_DIR, "temp", "scratch")
    sc_count = 0
    if os.path.exists(scratch):
        for item in os.listdir(scratch):
            if item.lower() == ".gitkeep":
                continue
            if _rm(os.path.join(scratch, item), args.dry_run):
                sc_count += 1
    print(f"• Temp Scratch         : {'found' if args.dry_run else 'purged'} {sc_count} item(s)")

    if not args.keep_user_files:
        u_count = 0
        for sub in ("outputs", "reference"):
            sd = os.path.join(SKILL_WS, sub)
            if os.path.exists(sd):
                for item in os.listdir(sd):
                    if item.lower() in (".gitkeep", "readme.md"):
                        continue
                    if _rm(os.path.join(sd, item), args.dry_run):
                        u_count += 1
        print(f"• Plane 2 Test Files   : {'found' if args.dry_run else 'purged'} {u_count} item(s)")

    if args.git_ready:
        hit = _rm(os.path.join(BASE_DIR, ".dev"), args.dry_run)
        print(f"• {'Developer Hub (.dev/)':<22}: {('found ' if args.dry_run else 'purged ') + '.dev' if hit else 'clean'}")

    pyc = 0
    for dp, dn, _ in os.walk(BASE_DIR):
        if "__pycache__" in dn:
            _rm(os.path.join(dp, "__pycache__"), args.dry_run)
            pyc += 1
    print(f"• Python Bytecode      : {'found' if args.dry_run else 'purged'} {pyc} __pycache__ dir(s)")

    if args.git_ready and not args.dry_run:
        rc = subprocess.run([sys.executable, "-B", os.path.join(BASE_DIR, "scripts", "self_heal.py"), "--quiet"]).returncode
        print(f"• Post-Clean Self-Heal : {'PASS (Exit 0)' if rc == 0 else 'WARN'}")
    print("=" * 68)
    return 0


if __name__ == "__main__":
    sys.exit(main())
