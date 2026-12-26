# Operating State (`governance/skill-architect/OPERATING-STATE.md`)

- **Suite:** `skill-architect` Two-Tier OS (`7 Tier A + 2 Tier B`)
- **Current Version:** `1.0.0`
- **Plane 2 Hub (Local Agents):** `~/Downloads/Skill Architect User/skill-architect/`
- **Verification Gates (`scripts/dev_mode.py release-check`):**
  1. Unified SemVer (`v1.0.0`) across all 7 Tier A skills & manifests
  2. Git hygiene (`.gitignore` guards + clean root)
  3. `python -B scripts/self_heal.py` — Two-Tier boundary + Python AST
  4. Synced `LICENSE.md` across root + all 7 Tier A skills & valid JSON schemas
  5. `skills/skill-audit/engine/audit_skill.py --target .` + `skills/skill-evals/engine/run_evals.py --target .`
  6. `skills/skill-audit/engine/crash_test_skill.py --target .`
