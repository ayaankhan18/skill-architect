# Reference: Harsh Audit Rubric (`skill-audit/references/harsh-audit-rubric.md`)

Classify every finding strictly by severity — never wave away a structural defect as "minor".

| Severity | Criteria | Gate Action |
|---|---|---|
| **CRITICAL** | Broken file links, Python AST syntax errors, uncaught script tracebacks in crash tests, Two-Tier boundary leaks, secret leaks, missing/mismatched `LICENSE.md`, failing native checker. | **HARD BLOCK** — must fix and re-audit before proceeding. |
| **HIGH** | Useless standalone half-skill in a plan, high trigger overlap without `"Do NOT use..."` boundary, unclear/metaphor filenames, unwanted agent dot-folders outside user selection, unlinked Markdown orphans, broken `#anchors`. | **BLOCK** — fix before build/release (triggers Pass 2 on plans). |
| **MEDIUM** | Monolith `SKILL.md` (>120 lines), missing `## Contents` TOC on docs > 80 lines, non-empty hero badge `alt`, missing `.gitignore` guards, Windows-unsafe shell calls. | **FIX RECOMMENDED** — clean up before tagging. |
| **LOW** | Stylistic copy polish, optional extra eval cases, minor Mermaid layout tweaks. | **ADVISORY** — log cleanly without blocking. |
