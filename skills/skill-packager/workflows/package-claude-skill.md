# Workflow: Package Portable Claude.ai `.skill` Archive (`skill-packager/workflows/package-claude-skill.md`)

Use this SOP to build upload-ready `.skill` archives for **Claude.ai** (Settings > Capabilities > Skills).

1. **Verify Target Skill Folder:** Confirm `<repo>/skills/<slug>/SKILL.md` exists and carries synced `LICENSE.md` and `VERSION`.
2. **Build & CRC-Verify Archive:**
   ```bash
   python -B engine/package_skill.py --target <repo> --mode skill --skill <slug> --out <output-dir>
   ```
   *(Omit `--skill <slug>` to package every Tier A skill under `skills/`.)*
3. **Confirm Clean Output:** Verify `CRC = OK`, zero `__pycache__` or hidden repo-only dot-folders inside the `.skill` archive, and report exact path + file count + MB size.
