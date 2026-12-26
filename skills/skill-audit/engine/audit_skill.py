#!/usr/bin/env python3
"""
audit_skill.py — Offline Skill Health Auditor & Upgrade Inspector (`skill-audit`)

Tier 2 offline/CI companion to Readme Studio MCP. Checks any skill repository for:
  1. Broken relative Markdown links, directory-only links, AND broken `#anchor` heading slugs
  2. Unlinked Markdown documentation orphans
  3. YAML frontmatter validity (single-line description >= 40 chars, .cursor rule `name:`)
  4. Trigger-token overlap across SKILL.md files + explicit `"Do NOT use..."` boundaries
  5. File-naming clarity (flags cryptic/metaphor filenames) & Two-Tier boundary hygiene
  6. Lightweight offline 3-stage token budget estimate (S1 frontmatter, S2 SKILL.md, S3 docs)
  7. Multi-OS path & shell portability (hardcoded user paths, Windows-unsafe `bash -n` calls)
  8. Top `## Contents` TOC on docs > 80 lines, hero badge `alt=""`, Python AST, JSON & hygiene
  9. `--inspect` upgrade mode: reports Already Exists vs Missing vs Native Checkers Found

Usage:
  python -B engine/audit_skill.py --target <repo-dir> [--json]
  python -B engine/audit_skill.py --inspect --target <existing-repo> [--json]
"""

import argparse
import ast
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
    "are", "your", "can", "also", "plus", "more", "out", "you", "its", "one",
}
UNCLEAR_FILENAME_RE = re.compile(r"(?:^|[-_])(hand|brain|misc|stuff|temp123|untitled)(?:[-_.]|$)", re.I)


def _tokens(text: str) -> set:
    words = re.findall(r"[a-z0-9][a-z0-9-]{2,}", text.lower())
    return {w for w in words if w not in STOPWORDS}


def _approx_tokens(text: str) -> int:
    return max(1, len(text) // 4) if text else 0


def _strip_code(text: str) -> str:
    no_fences = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]+`", "", no_fences)


def _github_slug(heading: str) -> str:
    h = re.sub(r"`([^`]*)`", r"\1", heading)
    h = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", h)
    h = re.sub(r"[*_~]", "", h).strip().lower()
    out = []
    for ch in h:
        if ch.isalnum() or ch in (" ", "-"):
            out.append(ch)
    slug = "".join(out).replace(" ", "-")
    return slug.strip("-")


def _extract_anchors(text: str) -> set:
    anchors = set()
    counts = {}
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            base = _github_slug(m.group(1))
            if not base:
                continue
            n = counts.get(base, 0)
            counts[base] = n + 1
            anchors.add(base if n == 0 else f"{base}-{n}")
        for am in re.finditer(r'id="([^"]+)"|name="([^"]+)"', line):
            anchors.add((am.group(1) or am.group(2)).strip().lower())
    return anchors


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


def inspect_repo(target_dir: str) -> dict:
    """Upgrade Inspector: maps what already exists vs what is missing + native checkers found."""
    root = os.path.abspath(target_dir)
    if not os.path.isdir(root):
        raise FileNotFoundError(f"Target directory not found: {root}")
    expected = {
        "canonical_rules": ".agents/rules/AGENTS.md",
        "root_skill_md": "SKILL.md",
        "routing_md": "ROUTING.md",
        "commands_md": "commands/COMMANDS.md",
        "agents_md": "AGENTS.md",
        "claude_md": "CLAUDE.md",
        "gemini_md": "GEMINI.md",
        "claude_plugin": ".claude-plugin/plugin.json",
        "install_sh": "install.sh",
        "bridge_script": "scripts/bridge_user_workspace.py",
        "self_heal_script": "scripts/self_heal.py",
        "cleanup_script": "scripts/cleanup_workspace.py",
        "dev_mode_script": "scripts/dev_mode.py",
        "docs_architecture": "docs/architecture.md",
        "docs_flow": "docs/flow.md",
        "docs_cli": "docs/cli_reference.md",
        "docs_dev": "docs/developer_guide.md",
        "governance": "governance/README.md",
        "schemas_dir": "schemas",
        "license_md": "LICENSE.md",
        "gitignore": ".gitignore",
    }
    present, missing = [], []
    for rel in expected.values():
        if os.path.exists(os.path.join(root, rel)):
            present.append(rel)
        else:
            missing.append(rel)

    native_checkers, skill_mds, version_files = [], [], []
    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            rel = os.path.relpath(os.path.join(dp, f), root).replace("\\", "/")
            if f == "SKILL.md":
                skill_mds.append(rel)
            if f in ("check_release.py", "doctor.py", "selftest.py", "run_acceptance.sh", "run_evals.py", "bench.py", "package_skill.py", "crash_test_skill.py"):
                native_checkers.append(rel)
            if f in ("VERSION", "package.json", "plugin.json"):
                version_files.append(rel)

    return {
        "target": root,
        "skill_entry_files": skill_mds,
        "version_manifests": version_files,
        "native_checkers_found": native_checkers,
        "already_present": present,
        "missing_os_components": missing,
    }


def audit_repo(target_dir: str) -> dict:
    root = os.path.abspath(target_dir)
    if not os.path.isdir(root):
        return {
            "target": root,
            "health_score": 0,
            "md_files": 0,
            "py_files": 0,
            "json_files": 0,
            "token_estimate": {"stage1_headers": 0, "stage2_skill_body": 0, "stage3_all_docs": 0},
            "errors": [f"Target directory not found: {root}"],
            "warnings": [],
        }

    errors, warnings = [], []
    md_files, py_files, json_files, sh_files = [], [], [], []
    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            full = os.path.join(dp, f)
            rel = os.path.relpath(full, root).replace("\\", "/")
            if UNCLEAR_FILENAME_RE.search(f):
                warnings.append(f"Unclear or metaphor filename detected: {rel} (use plain, self-explanatory naming)")
            if f.endswith((".md", ".mdc")):
                md_files.append(full)
            elif f.endswith(".py"):
                py_files.append(full)
            elif f.endswith(".json"):
                json_files.append(full)
            elif f.endswith(".sh"):
                sh_files.append(full)

    md_text, md_anchors = {}, {}
    for p in md_files:
        txt = open(p, encoding="utf-8", errors="replace").read()
        norm_p = os.path.normcase(os.path.normpath(p))
        md_text[norm_p] = txt
        md_anchors[norm_p] = _extract_anchors(txt)

    # 1. Markdown links, #anchors & orphan tracking
    linked_targets = set()
    for p in md_files:
        rel = os.path.relpath(p, root).replace("\\", "/")
        norm_p = os.path.normcase(os.path.normpath(p))
        txt = md_text[norm_p]
        lines = txt.splitlines()
        prose = _strip_code(txt)

        for m in re.finditer(r"\[[^\]]+\]\(([^)\s]+)\)", prose):
            href = m.group(1).strip()
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            if href.startswith("#"):
                slug = href[1:].strip().lower()
                if slug and slug not in md_anchors[norm_p]:
                    warnings.append(f"Broken #anchor in {rel}: {href}")
                continue
            parts = href.split("#", 1)
            clean_path = parts[0]
            anchor = parts[1].strip().lower() if len(parts) > 1 else ""
            resolved = os.path.normpath(os.path.join(os.path.dirname(p), clean_path))
            if not os.path.exists(resolved):
                errors.append(f"Broken link in {rel}: {href}")
            elif os.path.isdir(resolved):
                errors.append(f"Directory-only link in {rel}: {href} (link a specific file instead)")
            else:
                norm_res = os.path.normcase(resolved)
                linked_targets.add(norm_res)
                if anchor and norm_res in md_anchors and anchor not in md_anchors[norm_res]:
                    warnings.append(f"Broken cross-file #anchor in {rel}: {href}")

        if rel.startswith("docs/") and len(lines) > 80 and "## Contents" not in txt:
            warnings.append(f"{rel} has {len(lines)} lines without a '## Contents' TOC")

        if rel.endswith(".mdc"):
            fm = _parse_frontmatter(txt)
            if not fm.get("name"):
                warnings.append(f"{rel} is missing YAML 'name:' field in frontmatter")

    # 2. Markdown orphan check
    doc_buckets = ("docs/", "workflows/", "blueprints/", "process/", "design-system/", "references/")
    for p in md_files:
        rel = os.path.relpath(p, root).replace("\\", "/")
        if any(b in rel for b in doc_buckets) and not rel.endswith("README.md"):
            if os.path.normcase(os.path.normpath(p)) not in linked_targets:
                fname = os.path.basename(p)
                mentioned = any(
                    fname in md_text[os.path.normcase(os.path.normpath(m))]
                    for m in md_files if os.path.basename(m) == "SKILL.md"
                )
                if not mentioned:
                    warnings.append(f"Unlinked markdown orphan: {rel}")

    # 3. Two-Tier boundary check (if .agents/skills/ exists)
    t1_dir = os.path.join(root, "skills")
    t2_dir = os.path.join(root, ".agents", "skills")
    if os.path.isdir(t1_dir) and os.path.isdir(t2_dir):
        t1 = {d for d in os.listdir(t1_dir) if os.path.isdir(os.path.join(t1_dir, d)) and not d.startswith(".")}
        t2 = {d for d in os.listdir(t2_dir) if os.path.isdir(os.path.join(t2_dir, d)) and not d.startswith(".")}
        dups = sorted(t1 & t2)
        if dups:
            errors.append(f"Two-Tier skill boundary violation (cross-copied into both skills/ and .agents/skills/): {', '.join(dups)}")
        if not os.path.isfile(os.path.join(root, ".agents", "skills.json")):
            warnings.append("Two-Tier skills detected without .agents/skills.json bridge")

    # 4. SKILL.md frontmatter, trigger overlap & offline 3-stage token estimate
    root_skill = os.path.join(root, "SKILL.md")
    sub_skills = [p for p in md_files if os.path.basename(p) == "SKILL.md" and os.path.normcase(p) != os.path.normcase(root_skill)]
    s1_tokens, s2_tokens, s3_tokens = 0, 0, sum(_approx_tokens(t) for t in md_text.values())
    root_fm = _parse_frontmatter(md_text[os.path.normcase(os.path.normpath(root_skill))]) if os.path.exists(root_skill) else {}

    if os.path.exists(root_skill):
        desc = root_fm.get("description", "")
        s1_tokens += _approx_tokens(root_fm.get("name", "") + " " + desc)
        if desc in (">-", "|", ">", "|-") or len(desc) < 40:
            errors.append(f"Root SKILL.md description must be a single-line string >= 40 chars (found: {desc!r})")
        for sp in sub_skills:
            s_rel = os.path.relpath(sp, root).replace("\\", "/")
            s_raw = md_text[os.path.normcase(os.path.normpath(sp))]
            s_fm = _parse_frontmatter(s_raw)
            s_desc = s_fm.get("description", "")
            s1_tokens += _approx_tokens(s_fm.get("name", "") + " " + s_desc)
            s2_tokens = max(s2_tokens, _approx_tokens(s_raw))
            if s_desc in (">-", "|", ">", "|-") or len(s_desc) < 40:
                warnings.append(f"{s_rel} description is multi-line or too short ({len(s_desc)} chars)")
            if len(s_raw.splitlines()) > 120 or _approx_tokens(s_raw) > 2500:
                warnings.append(f"{s_rel} exceeds lean router budget ({len(s_raw.splitlines())} lines, ~{_approx_tokens(s_raw)}t)")
            t1, t2 = _tokens(desc), _tokens(s_desc)
            if t1 and t2:
                overlap = len(t1 & t2) / min(len(t1), len(t2))
                if overlap >= 0.25 and "do not" not in desc.lower():
                    warnings.append(f"Trigger overlap ({int(overlap * 100)}%) between SKILL.md and {s_rel} — add explicit 'Do NOT use...' boundary")

    # 5. README hero badge alt="" check
    readme_p = os.path.join(root, "README.md")
    if os.path.exists(readme_p):
        rtxt = md_text[os.path.normcase(os.path.normpath(readme_p))]
        bad_alts = re.findall(r'<img[^>]+img\.shields\.io/badge/[^>]+alt="([^"]+)"', rtxt)
        if bad_alts:
            warnings.append(f"README.md has {len(bad_alts)} hero badge(s) with non-empty alt text (set alt=\"\")")

    # 6. Python AST, JSON syntax & Multi-OS portability checks
    abs_user_re = re.compile(r"""(?:[A-Za-z]:\\Users\\[^\\\s"']+|/Users/[a-zA-Z0-9._-]+/|/home/[a-zA-Z0-9._-]+/)""")
    for p in py_files:
        rel = os.path.relpath(p, root).replace("\\", "/")
        src = open(p, encoding="utf-8", errors="replace").read()
        try:
            ast.parse(src, filename=p)
        except Exception as exc:
            errors.append(f"Python syntax error in {rel}: {exc}")
        if os.path.basename(p) not in ("audit_skill.py", "crash_test_skill.py"):
            if abs_user_re.search(src):
                warnings.append(f"Hardcoded machine user path detected in {rel} (use os.path.expanduser('~') or relative paths)")
            if re.search(r"subprocess\.run\(\s*\[\s*['\"]bash['\"]\s*,\s*['\"]-n['\"]\s*,\s*path\s*\]", src):
                warnings.append(f"Windows-unsafe `bash -n` call passing raw `path` in {rel} (pass POSIX relative path with cwd=ROOT)")

    for p in json_files:
        try:
            json.load(open(p, encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON in {os.path.relpath(p, root)}: {exc}")

    # 7. .gitignore & stray artifact hygiene
    gi_p = os.path.join(root, ".gitignore")
    if os.path.exists(gi_p):
        gi_lines = {l.strip() for l in open(gi_p, encoding="utf-8").read().splitlines()}
        for guard in (".dev/", "__pycache__/"):
            if guard not in gi_lines:
                warnings.append(f".gitignore missing recommended guard: {guard}")
    else:
        errors.append("Missing root .gitignore")

    for stray in ("inbox", ".dev", "dist", ".work", ".readme", ".readme-session.json"):
        if os.path.exists(os.path.join(root, stray)):
            warnings.append(f"Ephemeral artifact present in root: {stray}")

    score = max(0, 100 - len(errors) * 12 - len(warnings) * 3)
    return {
        "target": root,
        "health_score": score,
        "md_files": len(md_files),
        "py_files": len(py_files),
        "json_files": len(json_files),
        "token_estimate": {"stage1_headers": s1_tokens, "stage2_skill_body": s2_tokens, "stage3_all_docs": s3_tokens},
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Offline skill health auditor & upgrade inspector (Tier 2 fallback to Readme Studio MCP)")
    ap.add_argument("--target", default=".", help="Path to skill repository")
    ap.add_argument("--inspect", action="store_true", help="Run Upgrade Inspector (Already Exists vs Missing vs Native Checkers)")
    ap.add_argument("--json", action="store_true", help="Print JSON output")
    args = ap.parse_args()

    if args.inspect:
        try:
            info = inspect_repo(args.target)
        except FileNotFoundError as exc:
            print(f"[ERROR] {exc}")
            return 1
        if args.json:
            print(json.dumps(info, indent=2))
        else:
            print("=" * 68)
            print("  SKILL-AUDIT — UPGRADE INSPECTOR")
            print("=" * 68)
            print(f"• Target          : {info['target']}")
            print(f"• SKILL.md Files  : {', '.join(info['skill_entry_files']) or 'none'}")
            print(f"• Version Files   : {', '.join(info['version_manifests']) or 'none'}")
            print(f"• Native Checkers : {', '.join(info['native_checkers_found']) or 'none'}")
            print(f"• Already Present : {len(info['already_present'])} OS component(s)")
            print(f"• Missing OS Gaps : {len(info['missing_os_components'])} -> {', '.join(info['missing_os_components']) or 'none'}")
            print("=" * 68)
        return 0

    res = audit_repo(args.target)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        te = res["token_estimate"]
        print("=" * 68)
        print(f"  SKILL-AUDIT — OFFLINE HEALTH AUDIT ({res['health_score']}%)")
        print("=" * 68)
        print(f"• Target      : {res['target']}")
        print(f"• Scanned     : {res['md_files']} Markdown | {res['py_files']} Python | {res['json_files']} JSON")
        print(f"• Token Est.  : S1 ~{te['stage1_headers']}t | S2 ~{te['stage2_skill_body']}t | S3 ~{te['stage3_all_docs']}t (connect Readme MCP for full Agent POV)")
        print(f"• Errors      : {len(res['errors'])}")
        for e in res["errors"]:
            print(f"    [FAIL] {e}")
        print(f"• Warnings    : {len(res['warnings'])}")
        for w in res["warnings"]:
            print(f"    [WARN] {w}")
        print("=" * 68)
        print(f"  VERDICT: {'PASS (0 errors)' if not res['errors'] else 'NEEDS FIXES'}")
        print("=" * 68)
    return 0 if not res["errors"] else 1


if __name__ == "__main__":
    sys.exit(main())
