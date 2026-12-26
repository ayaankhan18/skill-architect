# Workflow: Package Dot-File-Safe Full Repository `.zip` (`skill-packager/workflows/package-repo-zip.md`)

Windows Explorer's built-in "Compress to ZIP" frequently skips dot-folders (`.agents/`, `.claude-plugin/`, `.cursor/`, `.github/`) and dot-files (`.gitignore`, `.gitkeep`). This workflow guarantees **100% dot-file & folder parity**.

1. **Run Git-Ready Cleanup First:**
   ```bash
   python -B scripts/cleanup_workspace.py --git-ready
   ```
2. **Build & Verify Dot-File-Safe `.zip`:**
   ```bash
   python -B engine/package_skill.py --target <repo> --mode repo-zip --out <output-dir>
   ```
3. **Verify Parity Table:** Confirm every non-excluded dot-folder and dot-file is counted, `zipfile.testzip() is None`, and `.git/`, `.dev/`, `__pycache__/`, `node_modules/`, and `.env*` are excluded cleanly.
