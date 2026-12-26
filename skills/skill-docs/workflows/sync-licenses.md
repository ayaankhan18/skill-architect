# Workflow: Sync Dual `LICENSE.md` & Liability Disclaimers (`skill-docs/workflows/sync-licenses.md`)

Follow [../references/licensing-and-disclaimers.md](../references/licensing-and-disclaimers.md):
1. **Verify Attribution & Scope:** Confirm `Copyright (c) 2026 Ayan Khan (ayaankhan18)` and confirm whether the repository bundles any third-party assets (fonts, models, datasets) requiring separate upstream notices (`SIL OFL 1.1`, `Apache-2.0`, etc.).
2. **Ensure Mandatory User Responsibility Clause:** Include Section 2 (`User Responsibility & No Author Liability`) stating end users are solely responsible for third-party asset legality and the author is not liable for unauthorized/copyrighted user-supplied content.
3. **Sync Byte-for-Byte Across All Packages:** Write identical `LICENSE.md` content to root `LICENSE.md` AND every standalone skill directory (`skills/<name>/LICENSE.md`) so standalone `install.sh` and `.skill` zip exports carry complete legal terms.
4. **Sync `README.md` License Footer:** Confirm `## License` in `README.md` links [LICENSE.md](../../LICENSE.md) and summarizes the User Responsibility disclaimer in 1 crisp line.
