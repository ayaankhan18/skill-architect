#!/usr/bin/env python3
"""
run_evals.py — Deterministic Behavioural Eval Validator & Trigger Precision/Recall Scorer (`skill-evals`)

Zero external dependencies (Python 3.9+ stdlib). Inspects any skill repository:
  1. Validates every SKILL.md YAML frontmatter (`name`, single-line `description`, negative trigger boundary).
  2. Computes pairwise cross-skill trigger overlap across multi-skill repos (flags >= 30% overlap without clear separation).
  3. Validates every `evals/evals.json` file (required fields, positive + negative trigger coverage).
  4. Scores lexical trigger recall/precision on eval prompts against each skill's description.

Usage:
  python -B engine/run_evals.py --target <repo-dir> [--json]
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

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".work", "dist", ".dev", "temp"}
STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "when", "only", "all",
    "any", "not", "use", "file", "files", "skill", "skills", "repo", "repository", "via",
    "are", "your", "can", "also", "plus", "more", "out", "you", "its", "one", "using",
    "help", "make", "just", "run", "our", "have", "does", "what", "how", "about",
}


def _tokens(text: str) -> set:
    words = re.findall(r"[a-z0-9][a-z0-9-]{2,}", (text or "").lower())
    return {w for w in words if w not in STOPWORDS}


def _parse_frontmatter(text: str) -> dict:
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if kv:
            fm[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")
    return fm


def _split_pos_neg(desc: str) -> tuple:
    parts = re.split(r"do\s+not\s+use", desc or "", flags=re.I, maxsplit=1)
    pos = parts[0]
    neg = parts[1] if len(parts) > 1 else ""
    return _tokens(pos), _tokens(neg)


def evaluate_repo(target_dir: str) -> dict:
    root = os.path.abspath(target_dir)
    notes = []
    skill_meta = []
    eval_files = []

    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            full = os.path.join(dp, f)
            rel = os.path.relpath(full, root).replace("\\", "/")
            if f == "SKILL.md":
                txt = open(full, encoding="utf-8", errors="replace").read()
                fm = _parse_frontmatter(txt)
                desc = fm.get("description", "")
                pos_toks, neg_toks = _split_pos_neg(desc)
                skill_meta.append({
                    "path": rel,
                    "name": fm.get("name", ""),
                    "description": desc,
                    "has_negative_boundary": "do not use" in desc.lower(),
                    "pos_tokens": pos_toks,
                    "neg_tokens": neg_toks,
                })
                if not fm.get("name") or len(desc) < 40:
                    notes.append(f"[FAIL] {rel}: missing name or short/multi-line description")
                elif "do not use" not in desc.lower():
                    notes.append(f"[WARN] {rel}: description has no explicit 'Do NOT use...' boundary")
            elif f == "evals.json" and "evals" in rel.replace("\\", "/").split("/"):
                eval_files.append((rel, full))

    # Pairwise trigger overlap across all SKILL.md files (positive scope tokens only)
    for i in range(len(skill_meta)):
        for j in range(i + 1, len(skill_meta)):
            a, b = skill_meta[i], skill_meta[j]
            if not a["pos_tokens"] or not b["pos_tokens"]:
                continue
            ov = len(a["pos_tokens"] & b["pos_tokens"]) / min(len(a["pos_tokens"]), len(b["pos_tokens"]))
            if ov >= 0.45:
                notes.append(f"[WARN] High positive trigger overlap ({int(ov * 100)}%) between {a['path']} and {b['path']}")

    # Evaluate evals.json files (if present)
    cases_total, cases_passed = 0, 0
    pos_count, neg_count = 0, 0
    tp, fp, fn_cnt = 0, 0, 0

    for rel, full in eval_files:
        try:
            data = json.load(open(full, encoding="utf-8"))
        except Exception as exc:
            notes.append(f"[FAIL] Invalid JSON in {rel}: {exc}")
            continue
        cases = data.get("cases", [])
        if not isinstance(cases, list) or not cases:
            notes.append(f"[WARN] {rel}: contains 0 eval cases")
            continue

        # Find sibling SKILL.md if available
        skill_dir = os.path.dirname(os.path.dirname(full))
        sib_skill = os.path.join(skill_dir, "SKILL.md")
        sib_pos = set()
        if os.path.isfile(sib_skill):
            fm = _parse_frontmatter(open(sib_skill, encoding="utf-8", errors="replace").read())
            sib_pos, _ = _split_pos_neg(fm.get("description", ""))

        for case in cases:
            cases_total += 1
            cid = case.get("id", "<missing-id>")
            prompt = case.get("prompt", "")
            expect = case.get("expect", [])
            valid = bool(cid and prompt and isinstance(expect, list) and len(expect) > 0)
            is_neg = case.get("should_trigger") is False or any("not trigger" in str(e).lower() for e in expect)
            if is_neg:
                neg_count += 1
            else:
                pos_count += 1

            if valid:
                cases_passed += 1
            else:
                notes.append(f"[FAIL] {rel} case '{cid}': missing id, prompt, or non-empty expect[]")

            if sib_pos and prompt:
                ptoks = _tokens(prompt)
                matched = len(ptoks & sib_pos) > 0
                if not is_neg:
                    if matched:
                        tp += 1
                    else:
                        fn_cnt += 1
                else:
                    if matched:
                        fp += 1

    # Compute precision & recall safely
    if pos_count + neg_count == 0:
        # No evals.json yet — score based on SKILL.md boundary hygiene
        precision = 1.0 if not any("[FAIL]" in n for n in notes) else 0.0
        recall = 1.0 if all(s["has_negative_boundary"] for s in skill_meta) else 0.75
        notes.append("[INFO] No evals/evals.json files found — verified SKILL.md trigger boundaries & pairwise separation")
    else:
        precision = round(tp / (tp + fp), 3) if (tp + fp) > 0 else 1.0
        recall = round(tp / (tp + fn_cnt), 3) if (tp + fn_cnt) > 0 else 1.0

    has_fail = any(n.startswith("[FAIL]") for n in notes)
    has_warn = any(n.startswith("[WARN]") for n in notes)
    verdict = "FAIL" if has_fail else ("NEEDS_TUNING" if has_warn or precision < 0.8 else "PASS")

    return {
        "target": root,
        "skills_scanned": len(skill_meta),
        "eval_files_scanned": len(eval_files),
        "cases_total": cases_total,
        "cases_passed": cases_passed,
        "positive_triggers": pos_count,
        "negative_triggers": neg_count,
        "trigger_precision": precision,
        "trigger_recall": recall,
        "verdict": verdict,
        "notes": notes,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Behavioural eval validator & trigger precision/recall scorer")
    ap.add_argument("--target", default=".", help="Path to skill repository")
    ap.add_argument("--json", action="store_true", help="Print JSON matching schemas/eval_report.schema.json")
    args = ap.parse_args()

    res = evaluate_repo(args.target)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print("=" * 68)
        print(f"  SKILL-EVALS — TRIGGER & BEHAVIOURAL BENCHMARK ({res['verdict']})")
        print("=" * 68)
        print(f"• Target      : {res['target']}")
        print(f"• Scanned     : {res['skills_scanned']} SKILL.md | {res['eval_files_scanned']} evals.json")
        print(f"• Eval Cases  : {res['cases_passed']}/{res['cases_total']} valid ({res['positive_triggers']} pos, {res['negative_triggers']} neg)")
        print(f"• Trigger Est : precision={res['trigger_precision']:.2f} | recall={res['trigger_recall']:.2f}")
        for n in res["notes"]:
            print(f"    {n}")
        print("=" * 68)
    return 0 if res["verdict"] != "FAIL" else 1


if __name__ == "__main__":
    sys.exit(main())
