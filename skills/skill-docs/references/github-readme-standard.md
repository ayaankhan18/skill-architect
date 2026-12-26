# Reference: Flagship GitHub README Standard (`skill-docs/references/github-readme-standard.md`)

Every skill repository's root `README.md` follows this exact ~220–250 line cadence so your entire portfolio looks unmistakably cohesive on GitHub.com.

## 1. Centered Hero Block (Exact GitHub-Verified Structure)
```html
<div align="center">

# Human Skill Title (`skill-slug`)

### *The Cross-Agent, [Domain Value Prop] · Open Agent Skill*

**Coding Agents & Web Chatbots · Key Pillar 1 · Key Pillar 2 · Key Pillar 3 · Zero Hallucinations**

<p align="center" style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px;"><a href="..." style="display:inline-block;"><img src="https://img.shields.io/badge/version-1.0.0-5b46e8?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> ... </p>

<p align="center"><a href="#quick-start-60-seconds">Quick Start</a> · <a href="#core-capabilities">Capabilities</a> · <a href="#cross-agent-architecture">Cross-Agent Boot</a> · <a href="#production-guardrails">Safety Guardrails</a> · <a href="#documentation-and-manuals">Manuals &amp; CLI</a> · <a href="#workspace-hygiene-and-git-ready-reset">Git-Ready Reset</a></p>

</div>
```

### Mandatory Badge Rules
- **Color Palette Order (7 pills max):** `#5b46e8` (version) -> `#f59e0b` (code licence) -> `#10b981` (assets/fonts/skill) -> `#059669` (scope/evals) -> `#0f172a` (`Works_With-Antigravity_%7C_Claude_Code_%26_.ai_%7C_Cursor_%7C_Codex`) -> `#7c3aed` (domain superpower / MCP) -> `#2563eb` (runtime engine).
- **Always `alt=""` on hero badge `<img>` tags:** Prevents strict Markdown previewers from printing duplicate italic text lines underneath every pill.

## 2. Exact Section Order (9 Tight Sections)
1. `> [!TIP]` Callout + 1 bold intro paragraph covering exact target surface(s) + compact `## Contents`
2. `## Cross-Agent Architecture` — Mermaid `flowchart LR` + Root Entry File table (only files present in the repo!)
3. `## Core Capabilities` — Numbered table mapping each capability to its exact reference file (zero directory-only links!)
4. `## Quick Start (60 Seconds)` — 3 numbered steps: Install, Verify, Run
5. `## Production Guardrails` — Compact table of hard safety & hygiene guarantees
6. `## File Architecture Map` (or `## Project structure` if required by a native checker) — Crisp annotated tree showing every folder and file role
7. `## Workspace Hygiene and Git-Ready Reset` — 1 crisp bash block (`cleanup_workspace.py` + `dev_mode.py`)
8. `## Documentation and Manuals` — Compact bullet index linking `docs/`, `commands/`, and `governance/`
9. `## License` — Copyright **Ayan Khan** (`ayaankhan18`), licence summary, third-party notices link, and User Responsibility Disclaimer
