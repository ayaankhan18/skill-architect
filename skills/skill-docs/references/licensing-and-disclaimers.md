# Reference: Licensing, Attribution & Liability Disclaimers (`skill-docs/references/licensing-and-disclaimers.md`)

## 1. Dual Synced `LICENSE.md` Rule
When any skill folder (`skills/<slug>/`) is distributed standalone via `install.sh` or `.skill` zip upload, the licence text must travel inside it:
- Keep **root `LICENSE.md`** (for GitHub licence detection) and **`skills/<slug>/LICENSE.md`** (for standalone portability).
- Keep the core MIT or Apache-2.0 text **byte-for-byte identical** across root and every skill folder.
- Always attribute: `Copyright (c) 2026 Ayan Khan (ayaankhan18)`.

## 2. Third-Party Assets Separation
- Never claim MIT/Apache covers bundled fonts, ML models, or datasets that carry their own licences (such as SIL OFL 1.1 fonts or Apache-2.0 models).
- Keep original upstream licence texts unchanged in a dedicated `licenses/` subfolder and list every bundled asset + source in `LICENSE.md` or `THIRD-PARTY-NOTICES.md`.

## 3. Mandatory User Responsibility & No Author Liability Clause
Include this explicit clause in root `LICENSE.md`, every `skills/<slug>/LICENSE.md`, and a 1-line pointer under `## License` in `README.md`:
- Users are **solely responsible** for verifying that they hold the legal right and licence for any third-party fonts, photos, logos, trademarks, datasets, models, or copy they supply or publish.
- The author (**Ayan Khan**) and contributors provide the software "as is" and are **not responsible or liable** if an end user supplies or publishes copyrighted, unlicensed, or unauthorized material without permission.
- Third-party product and tool names (Photoshop, Claude, Codex, Cursor, Gemini, Antigravity, GitHub) belong to their respective owners and imply no affiliation.
