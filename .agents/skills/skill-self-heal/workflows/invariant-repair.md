# Workflow: Invariant & Two-Tier Boundary Repair (`skill-self-heal/workflows/invariant-repair.md`)

1. **Verify Two-Tier Boundary:**
   - **Tier A (`skills/` ONLY):** `skill-planner`, `skill-creator`, `skill-edit`, `skill-docs`, `skill-evals`, `skill-audit`, `skill-packager`.
   - **Tier B (`.agents/skills/` ONLY):** `skill-interact`, `skill-self-heal`.
   - **Bridge file:** `.agents/skills.json` must list `skills` and `.agents/skills`.
   - Never cross-copy Tier A skills into `.agents/skills/` or Tier B skills into `skills/`.
2. **Restore Required Directories & `.gitkeep` Files:**
   - Run `python -B scripts/self_heal.py` to recreate missing directories (`temp/scratch/`, `schemas/`, `governance/`, `docs/`) and `.gitkeep` markers idempotently.
3. **Verify Dual `LICENSE.md` & Version Parity:**
   - Confirm root `LICENSE.md` matches every `skills/<name>/LICENSE.md` byte-for-byte.
   - Confirm `VERSION`, `SKILL.md` metadata, `.claude-plugin/plugin.json`, and `README.md` badge all match (`v1.0.0` unless bumped explicitly).
4. **Verify Clean Hygiene:**
   - Confirm `.gitignore` guards `.dev/`, `__pycache__/`, and `node_modules/`, and zero stray hidden session folders exist inside the repository.
