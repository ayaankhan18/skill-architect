# Suite Operating State (`governance/suite/OPERATING-STATE.md`)

- **Umbrella Repository:** `skill-architect` (`7 Tier A + 2 Tier B`)
- **Current Version:** `1.0.0` (locked across all 7 Tier A skills & root manifests)
- **Plane 2 Hub (Local Agents):** `~/Downloads/Skill Architect User/skill-architect/`
- **6-Gate Verification (`scripts/dev_mode.py release-check`):**
  1. Unified SemVer (`v1.0.0`) across all 7 Tier A skills & manifests
  2. Git hygiene (`.gitignore` guards + spotless root)
  3. `python -B scripts/self_heal.py` — Two-Tier boundary + full Python AST
  4. Byte-identical `LICENSE.md` across root + all 7 Tier A skills & valid JSON schemas
  5. `skills/skill-audit/engine/audit_skill.py --target .` + `skills/skill-evals/engine/run_evals.py --target .` (42 real eval cases)
  6. `skills/skill-audit/engine/crash_test_skill.py --target .`
