#!/usr/bin/env python3
"""
self_heal.py — Autonomous Two-Tier Boundary, Invariant & AST Self-Healing Engine for skill-architect
"""

import argparse
import ast
import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SKILL_WS = os.path.expanduser("~/Downloads/Skill Architect User/skill-architect")

EXPECTED_TIER_A = sorted([
    "skill-planner",
    "skill-creator",
    "skill-edit",
    "skill-docs",
    "skill-evals",
    "skill-audit",
    "skill-packager",
])
EXPECTED_TIER_B = sorted([
    "skill-interact",
    "skill-self-heal",
])

REQUIRED_DIRS = [
    ".agents",
    ".agents/rules",
    ".agents/skills",
    ".claude-plugin",
    "commands",
    "docs",
    "governance",
    "governance/suite",
    "schemas",
    "scripts",
    "skills",
    "temp",
    "temp/scratch",
] + [f"skills/{s}" for s in EXPECTED_TIER_A] + [f"governance/{s}" for s in EXPECTED_TIER_A] + [f".agents/skills/{s}" for s in EXPECTED_TIER_B]

GITKEEP_DIRS = ["temp", "temp/scratch"]


def main() -> int:
    ap = argparse.ArgumentParser(description="Autonomous Two-Tier invariant & AST verifier for skill-architect")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    repaired_dirs, repaired_keeps = 0, 0
    for rel in REQUIRED_DIRS:
        p = os.path.join(ROOT_DIR, rel)
        if not os.path.exists(p):
            os.makedirs(p, exist_ok=True)
            repaired_dirs += 1
    for rel in GITKEEP_DIRS:
        keep = os.path.join(ROOT_DIR, rel, ".gitkeep")
        if not os.path.exists(keep):
            with open(keep, "w", encoding="utf-8") as f:
                f.write("")
            repaired_keeps += 1

    for sub in ("reference", "outputs"):
        os.makedirs(os.path.join(SKILL_WS, sub), exist_ok=True)

    # Strict Two-Tier Skill Boundary Check
    t1_root = os.path.join(ROOT_DIR, "skills")
    t2_root = os.path.join(ROOT_DIR, ".agents", "skills")
    t1_dirs = sorted(d for d in os.listdir(t1_root) if os.path.isdir(os.path.join(t1_root, d)) and not d.startswith("."))
    t2_dirs = sorted(d for d in os.listdir(t2_root) if os.path.isdir(os.path.join(t2_root, d)) and not d.startswith("."))
    t1_ok = t1_dirs == EXPECTED_TIER_A and all(os.path.isfile(os.path.join(t1_root, s, "SKILL.md")) for s in EXPECTED_TIER_A)
    t2_ok = t2_dirs == EXPECTED_TIER_B and all(os.path.isfile(os.path.join(t2_root, s, "SKILL.md")) for s in EXPECTED_TIER_B)

    bridge_p = os.path.join(ROOT_DIR, ".agents", "skills.json")
    bridge_ok = False
    if os.path.isfile(bridge_p):
        try:
            bdata = json.load(open(bridge_p, encoding="utf-8"))
            paths = {e.get("path") for e in bdata.get("entries", []) if isinstance(e, dict)}
            bridge_ok = {"skills", ".agents/skills"}.issubset(paths)
        except Exception:
            bridge_ok = False

    # AST Check all Python scripts across scripts/ and skills/*/engine/
    ast_ok, ast_fail = 0, []
    scan_roots = [os.path.join(ROOT_DIR, "scripts"), os.path.join(ROOT_DIR, "skills")]
    for folder in scan_roots:
        for dp, dn, fn in os.walk(folder):
            dn[:] = [d for d in dn if d not in ("__pycache__", "node_modules", ".dev")]
            for f in sorted(fn):
                if not f.endswith(".py"):
                    continue
                p = os.path.join(dp, f)
                try:
                    ast.parse(open(p, encoding="utf-8").read(), filename=p)
                    ast_ok += 1
                except Exception as exc:
                    ast_fail.append((os.path.relpath(p, ROOT_DIR), str(exc)))

    healthy = t1_ok and t2_ok and bridge_ok and not ast_fail
    if not args.quiet or not healthy:
        print("=" * 66)
        print("  SKILL-ARCHITECT OS — AUTONOMOUS SELF-HEALING ENGINE")
        print("=" * 66)
        print(f"[*] Invariant Directories : Verified ({repaired_dirs} repaired, {repaired_keeps} .gitkeeps restored)")
        print(f"[*] Tier A Skills (7)     : {'OK (' + ', '.join(t1_dirs) + ')' if t1_ok else f'UNEXPECTED ({t1_dirs})'}")
        print(f"[*] Tier B Skills (2)     : {'OK (' + ', '.join(t2_dirs) + ')' if t2_ok else f'UNEXPECTED ({t2_dirs})'}")
        print(f"[*] .agents/skills.json   : {'OK' if bridge_ok else 'MISSING OR INVALID'}")
        print(f"[*] Python Scripts AST    : {ast_ok} passed, {len(ast_fail)} failed")
        for rel, err in ast_fail:
            print(f"    [FAIL] {rel}: {err}")
        print("=" * 66)
        print(f"  STATUS: {'HEALTHY — ALL INVARIANTS PASS (Exit 0)' if healthy else 'ISSUES DETECTED (Exit 1)'}")
        print("=" * 66)
    return 0 if healthy else 1


if __name__ == "__main__":
    sys.exit(main())
