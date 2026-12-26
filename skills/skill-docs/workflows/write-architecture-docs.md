# Workflow: Author Mermaid Architecture, Flow & CLI Manuals (`skill-docs/workflows/write-architecture-docs.md`)

1. **`docs/architecture.md`:** Include top `## Contents` TOC, Mermaid system diagram, annotated complete File Architecture Map, pattern/surface notes, JSON schema links, and Deterministic Tooling Matrix linking every script file directly.
2. **`docs/flow.md`:** Include top `## Contents` TOC and clean Mermaid `flowchart TD` / `flowchart LR` diagrams covering core execution, environment-aware reference handling (if local/both), and audit/release gates. Quote all node labels containing parentheses or brackets (`id["Label (Detail)"]`).
3. **`docs/cli_reference.md`:** Document exact verified CLI flags for every engine and root OS script with concrete copy-paste examples.
4. **`docs/developer_guide.md` & `governance/README.md`:** Document maintainer workflow (`dev_mode.py`), `.gitignore` link, ADR registry (`DECISION-LOG.md`), `OPERATING-STATE.md`, and link every doc/manifest file so zero unlinked orphans exist.
5. **Anchor & Placeholder Hygiene:** Verify every `#anchor` in every `## Contents` TOC matches GitHub slug rules and prefix example paths from external repos with `<repo>/...`.
