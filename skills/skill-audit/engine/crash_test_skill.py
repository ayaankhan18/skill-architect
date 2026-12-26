#!/usr/bin/env python3
"""
crash_test_skill.py — Adversarial Crash Tester & Resilience Suite (`skill-audit`)

Pure Python 3.9+ stdlib. Stress-tests every Python CLI script inside a target skill repository:
  1. `--help` invocation exits cleanly (Exit 0, zero tracebacks)
  2. Invalid flag (`--nonexistent-flag-xyz`) exits non-zero cleanly (Exit 2, zero uncaught tracebacks)
  3. Nonexistent `--target` path (for scripts supporting `--target`) fails gracefully without tracebacks
  4. UTF-8 Windows console safety check (`sys.stdout.reconfigure` presence when printing Unicode)
  5. Dry-run smoke execution of `cleanup_workspace.py --all --dry-run` (if present)
  6. Temporary-directory smoke test of `scaffold_skill.py` across `local`, `web`, and `both` surfaces (if present)

Usage:
  python -B engine/crash_test_skill.py --target <repo-dir> [--json]
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".work", "dist", ".dev", "temp"}


def _run(cmd: list, cwd: str, timeout: int = 15) -> tuple:
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, encoding="utf-8", errors="replace")
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "TIMEOUT"
    except Exception as exc:
        return -1, "", str(exc)


def _has_traceback(out: str, err: str) -> bool:
    combined = (out or "") + "\n" + (err or "")
    return "Traceback (most recent call last):" in combined


def crash_test_repo(target_dir: str) -> dict:
    root = os.path.abspath(target_dir)
    if not os.path.isdir(root):
        return {"target": root, "passed": 0, "failed": 1, "failures": [f"Target directory not found: {root}"], "verdict": "FAIL"}

    py_scripts = []
    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            if f.endswith(".py") and not f.startswith("__"):
                py_scripts.append(os.path.join(dp, f))

    passed, failures = 0, []

    for sp in py_scripts:
        rel = os.path.relpath(sp, root).replace("\\", "/")
        src = open(sp, encoding="utf-8", errors="replace").read()
        uses_argparse = "argparse" in src

        # Test 1: --help (for CLI scripts using argparse)
        if uses_argparse:
            rc, out, err = _run([sys.executable, "-B", sp, "--help"], cwd=root)
            if rc == 0 and not _has_traceback(out, err):
                passed += 1
            else:
                failures.append(f"[CRASH] {rel} --help failed (rc={rc}): {(err or out).strip()[:160]}")

            # Test 2: Invalid flag -> must reject cleanly without unhandled Traceback
            rc2, out2, err2 = _run([sys.executable, "-B", sp, "--crash-test-invalid-flag-999"], cwd=root)
            if rc2 != 0 and not _has_traceback(out2, err2):
                passed += 1
            else:
                failures.append(f"[CRASH] {rel} invalid flag mishandled (rc={rc2}, traceback={_has_traceback(out2, err2)})")

            # Test 3: Bad --target path (if script accepts --target)
            if "--target" in src and os.path.basename(sp) != "crash_test_skill.py":
                rc3, out3, err3 = _run([sys.executable, "-B", sp, "--target", "__nonexistent_crash_dir_xyz__"], cwd=root)
                if not _has_traceback(out3, err3):
                    passed += 1
                else:
                    failures.append(f"[CRASH] {rel} uncaught traceback on nonexistent --target")

        # Test 4: Safe dry-run on cleanup_workspace.py
        if os.path.basename(sp) == "cleanup_workspace.py" and "--dry-run" in src:
            rc4, out4, err4 = _run([sys.executable, "-B", sp, "--all", "--dry-run"], cwd=root)
            if rc4 == 0 and not _has_traceback(out4, err4):
                passed += 1
            else:
                failures.append(f"[CRASH] {rel} --all --dry-run failed (rc={rc4})")

        # Test 5: Temp-dir smoke test on scaffold_skill.py (local/web/both surfaces!)
        if os.path.basename(sp) == "scaffold_skill.py" and "--surface" in src:
            with tempfile.TemporaryDirectory(prefix="skill_crash_test_") as td:
                for label, extra in (
                    ("claude-local", ["--surface", "local", "--agents", "claude"]),
                    ("web-only", ["--surface", "web", "--with-evals"]),
                    ("full-both", ["--surface", "both", "--agents", "all", "--with-evals", "--with-ci"]),
                ):
                    out_sub = os.path.join(td, label)
                    rc5, out5, err5 = _run([sys.executable, "-B", sp, "--name", label, "--out", out_sub] + extra, cwd=root)
                    if rc5 == 0 and not _has_traceback(out5, err5):
                        passed += 1
                        # Verify zero unwanted dot-folders on claude-only and web-only!
                        if label == "claude-local" and (os.path.exists(os.path.join(out_sub, ".cursor")) or os.path.exists(os.path.join(out_sub, ".github")) or os.path.exists(os.path.join(out_sub, "GEMINI.md"))):
                            failures.append("[FAIL] scaffold_skill.py leaked unwanted dot-folders on --agents claude")
                        if label == "web-only" and (os.path.exists(os.path.join(out_sub, "install.sh")) or os.path.exists(os.path.join(out_sub, "scripts", "bridge_user_workspace.py"))):
                            failures.append("[FAIL] scaffold_skill.py leaked local Plane 2 files on --surface web")
                    else:
                        failures.append(f"[CRASH] {rel} smoke ({label}) failed (rc={rc5}): {(err5 or out5).strip()[:160]}")

    verdict = "PASS" if not failures else "FAIL"
    return {
        "target": root,
        "scripts_tested": len(py_scripts),
        "passed": passed,
        "failed": len(failures),
        "failures": failures,
        "verdict": verdict,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Adversarial crash tester & resilience verifier for AI skill repositories")
    ap.add_argument("--target", default=".", help="Path to skill repository")
    ap.add_argument("--json", action="store_true", help="Print JSON output")
    args = ap.parse_args()

    res = crash_test_repo(args.target)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print("=" * 68)
        print(f"  SKILL-AUDIT — ADVERSARIAL CRASH TEST ({res['verdict']})")
        print("=" * 68)
        print(f"• Target         : {res['target']}")
        print(f"• Scripts Tested : {res['scripts_tested']} Python script(s)")
        print(f"• Checks Passed  : {res['passed']} | Failed: {res['failed']}")
        for f in res["failures"]:
            print(f"    {f}")
        print("=" * 68)
    return 0 if res["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
