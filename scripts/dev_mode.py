#!/usr/bin/env python3
"""
dev_mode.py — Maintainer Mode & 6-Gate Pre-Push Release Checker for skill-architect Two-Tier OS
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEV_DIR = os.path.join(BASE_DIR, ".dev")
DEV_SUBDIRS = ("plans", "audits", "releases", "sandbox")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
TIER_A_SKILLS = [
    "skill-planner",
    "skill-creator",
    "skill-edit",
    "skill-docs",
    "skill-evals",
    "skill-audit",
    "skill-packager",
]


def _read_versions() -> dict:
    versions = {
        "root SKILL.md": None,
        ".claude-plugin": None,
        "README.md (badge)": None,
    }
    root_sm = os.path.join(BASE_DIR, "SKILL.md")
    if os.path.exists(root_sm):
        m = re.search(r'(?m)^\s*version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?\s*$', open(root_sm, encoding="utf-8").read())
        if m:
            versions["root SKILL.md"] = m.group(1)

    pj = os.path.join(BASE_DIR, ".claude-plugin", "plugin.json")
    if os.path.exists(pj):
        versions[".claude-plugin"] = json.load(open(pj, encoding="utf-8")).get("version")

    rm = os.path.join(BASE_DIR, "README.md")
    if os.path.exists(rm):
        m = re.search(r"img\.shields\.io/badge/version-([0-9]+\.[0-9]+\.[0-9]+)-", open(rm, encoding="utf-8").read())
        if m:
            versions["README.md (badge)"] = m.group(1)

    for s in TIER_A_SKILLS:
        vf = os.path.join(BASE_DIR, "skills", s, "VERSION")
        versions[f"{s}/VERSION"] = open(vf, encoding="utf-8").read().strip() if os.path.exists(vf) else None
        sm = os.path.join(BASE_DIR, "skills", s, "SKILL.md")
        if os.path.exists(sm):
            m = re.search(r'(?m)^\s*version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?\s*$', open(sm, encoding="utf-8").read())
            versions[f"{s}/SKILL.md"] = m.group(1) if m else None
        else:
            versions[f"{s}/SKILL.md"] = None
    return versions


def cmd_init(_args) -> int:
    os.makedirs(DEV_DIR, exist_ok=True)
    for sub in DEV_SUBDIRS:
        os.makedirs(os.path.join(DEV_DIR, sub), exist_ok=True)
    idx = os.path.join(DEV_DIR, "INDEX.md")
    with open(idx, "w", encoding="utf-8") as f:
        f.write(f"# skill-architect — Developer Hub (`.dev/INDEX.md`)\n\n> Updated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | 100% Gitignored\n")
    print("[OK] Developer hub ready: .dev/INDEX.md")
    return 0


def cmd_status(_args) -> int:
    vers = _read_versions()
    aligned = len({v for v in vers.values() if v}) == 1 and None not in vers.values()
    print("=" * 66)
    print("  SKILL-ARCHITECT OS — DEVELOPER STATUS")
    print("=" * 66)
    for k, v in vers.items():
        print(f"  - {k:<28}: {v or 'NOT FOUND'}")
    print(f"  -> Alignment Status : {'PASS (Unified)' if aligned else 'DRIFT DETECTED'}")
    print("=" * 66)
    return 0


def cmd_bump(args) -> int:
    new_ver = args.version.lstrip("v").strip()
    if not SEMVER_RE.match(new_ver):
        print(f"[ERROR] Invalid SemVer '{args.version}'")
        return 1
    if not args.dry_run:
        sm_paths = [os.path.join(BASE_DIR, "SKILL.md")] + [os.path.join(BASE_DIR, "skills", s, "SKILL.md") for s in TIER_A_SKILLS]
        for s in TIER_A_SKILLS:
            with open(os.path.join(BASE_DIR, "skills", s, "VERSION"), "w", encoding="utf-8") as f:
                f.write(new_ver + "\n")
        for p in sm_paths:
            if os.path.exists(p):
                txt = open(p, encoding="utf-8").read()
                txt, _ = re.subn(r'(?m)^(\s*version:\s*"?)[0-9]+\.[0-9]+\.[0-9]+("?\s*)$', rf"\g<1>{new_ver}\g<2>", txt)
                with open(p, "w", encoding="utf-8") as f:
                    f.write(txt)
        pj = os.path.join(BASE_DIR, ".claude-plugin", "plugin.json")
        d = json.load(open(pj, encoding="utf-8"))
        d["version"] = new_ver
        with open(pj, "w", encoding="utf-8") as f:
            json.dump(d, f, indent=2)
            f.write("\n")
        rm = os.path.join(BASE_DIR, "README.md")
        rtxt = open(rm, encoding="utf-8").read()
        rtxt, _ = re.subn(r"(img\.shields\.io/badge/version-)[0-9]+\.[0-9]+\.[0-9]+(-)", rf"\g<1>{new_ver}\g<2>", rtxt)
        with open(rm, "w", encoding="utf-8") as f:
            f.write(rtxt)
    print(f"[{'DRY RUN' if args.dry_run else 'OK'}] Synchronized all 7 Tier A skills & manifests -> v{new_ver}")
    return 0


def cmd_release_check(_args) -> int:
    failures = []
    print("=" * 68)
    print("  SKILL-ARCHITECT OS — 6-GATE PRE-PUSH RELEASE GATE")
    print("=" * 68)

    # 1. Version alignment across all 7 skills & manifests
    vers = _read_versions()
    uv = {v for v in vers.values() if v}
    if len(uv) == 1 and None not in vers.values():
        print(f"[PASS] 1/6 Version Alignment : Unified at v{next(iter(uv))} across all 7 Tier A skills")
    else:
        print(f"[FAIL] 1/6 Version Alignment : {vers}")
        failures.append("version")

    # 2. Git hygiene
    gi_lines = {l.strip() for l in open(os.path.join(BASE_DIR, ".gitignore"), encoding="utf-8").read().splitlines()}
    missing = [g for g in (".dev/", "__pycache__/", "node_modules/") if g not in gi_lines]
    unwanted = [x for x in ("inbox", ".dev", "dist", ".work", ".readme", ".readme-session.json") if os.path.exists(os.path.join(BASE_DIR, x))]
    if not missing and not unwanted:
        print("[PASS] 2/6 Git Hygiene Gate  : .gitignore OK, clean root")
    else:
        print(f"[FAIL] 2/6 Git Hygiene Gate  : missing={missing} unwanted={unwanted}")
        failures.append("hygiene")

    # 3. Two-Tier self_heal.py
    sh = subprocess.run([sys.executable, "-B", os.path.join(BASE_DIR, "scripts", "self_heal.py")], capture_output=True, text=True)
    if sh.returncode == 0:
        print("[PASS] 3/6 Self-Heal & AST   : 7 Tier A + 2 Tier B invariants & Python AST passed (Exit 0)")
    else:
        print("[FAIL] 3/6 Self-Heal & AST")
        print(sh.stdout[-500:])
        failures.append("self_heal")

    # 4. Synced LICENSE parity across root + all 7 skills & JSON schemas
    lic_root = open(os.path.join(BASE_DIR, "LICENSE.md"), encoding="utf-8").read()
    lic_mismatches = [
        s for s in TIER_A_SKILLS
        if not os.path.exists(os.path.join(BASE_DIR, "skills", s, "LICENSE.md"))
        or open(os.path.join(BASE_DIR, "skills", s, "LICENSE.md"), encoding="utf-8").read() != lic_root
    ]
    schemas_dir = os.path.join(BASE_DIR, "schemas")
    s_files = [os.path.join(schemas_dir, f) for f in sorted(os.listdir(schemas_dir)) if f.endswith(".json")]
    bad_json = []
    for jf in s_files:
        try:
            json.load(open(jf, encoding="utf-8"))
        except Exception as exc:
            bad_json.append(str(exc))
    if not lic_mismatches and s_files and not bad_json:
        print(f"[PASS] 4/6 Licences & Schemas: All 7 skills synced to root LICENSE, {len(s_files)} schema(s) valid")
    else:
        print(f"[FAIL] 4/6 Licences & Schemas: lic_mismatches={lic_mismatches} bad_json={bad_json}")
        failures.append("schemas")

    # 5. skill-audit offline audit_skill.py + skill-evals run_evals.py
    au = subprocess.run(
        [sys.executable, "-B", os.path.join(BASE_DIR, "skills", "skill-audit", "engine", "audit_skill.py"), "--target", BASE_DIR],
        capture_output=True, text=True,
    )
    ev = subprocess.run(
        [sys.executable, "-B", os.path.join(BASE_DIR, "skills", "skill-evals", "engine", "run_evals.py"), "--target", BASE_DIR],
        capture_output=True, text=True,
    )
    if au.returncode == 0 and ev.returncode == 0:
        score_line = [l for l in au.stdout.splitlines() if "HEALTH AUDIT" in l]
        print(f"[PASS] 5/6 Audit & Evals Gate: {score_line[0].strip() if score_line else 'PASS'} | trigger evals PASS")
    else:
        print("[FAIL] 5/6 Audit & Evals Gate")
        if au.returncode != 0:
            print(au.stdout[-500:])
        if ev.returncode != 0:
            print(ev.stdout[-500:])
        failures.append("audit_evals")

    # 6. skill-audit adversarial crash_test_skill.py
    ct = subprocess.run(
        [sys.executable, "-B", os.path.join(BASE_DIR, "skills", "skill-audit", "engine", "crash_test_skill.py"), "--target", BASE_DIR],
        capture_output=True, text=True,
    )
    if ct.returncode == 0:
        print("[PASS] 6/6 Crash-Test Gate   : Adversarial CLI resilience suite PASS (Exit 0)")
    else:
        print("[FAIL] 6/6 Crash-Test Gate")
        print(ct.stdout[-500:])
        failures.append("crash_test")

    print("=" * 68)
    print("VERDICT: " + (f"BLOCKED ({len(failures)} gate(s) failed)" if failures else "READY TO TAG & PUSH"))
    return 1 if failures else 0


def cmd_clean(args) -> int:
    if os.path.exists(DEV_DIR) and not args.dry_run:
        shutil.rmtree(DEV_DIR, ignore_errors=True)
    print("[OK] dev_mode clean complete")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Maintainer / Developer Mode CLI for skill-architect Two-Tier OS")
    sub = ap.add_subparsers(dest="command", required=True)
    p_init = sub.add_parser("init")
    p_init.add_argument("--feature")
    p_init.set_defaults(func=cmd_init)
    p_st = sub.add_parser("status")
    p_st.set_defaults(func=cmd_status)
    p_b = sub.add_parser("bump")
    p_b.add_argument("version")
    p_b.add_argument("--dry-run", action="store_true")
    p_b.set_defaults(func=cmd_bump)
    p_rc = sub.add_parser("release-check")
    p_rc.set_defaults(func=cmd_release_check)
    p_cl = sub.add_parser("clean")
    p_cl.add_argument("--dry-run", action="store_true")
    p_cl.set_defaults(func=cmd_clean)
    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
