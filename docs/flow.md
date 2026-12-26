# 🔄 skill-architect — Operational Flows (`docs/flow.md`)

## Contents

- [Flow 1: Full 7-Skill Lifecycle With 3 Recurring Audit Checkpoints](#flow-1-full-7-skill-lifecycle-with-3-recurring-audit-checkpoints)
- [Flow 2: Environment-Aware Reference Flow (Local Agents vs Web Chatbots)](#flow-2-environment-aware-reference-flow-local-agents-vs-web-chatbots)
- [Flow 3: 6-Gate Pre-Push Release Pipeline](#flow-3-6-gate-pre-push-release-pipeline)

---

## Flow 1: Full 7-Skill Lifecycle With 3 Recurring Audit Checkpoints

```mermaid
flowchart TD
    Start(["User Idea, Existing Folder, or New Version"]) --> S1["1. skill-planner\nplan.md + skill-spec.json (+ Live Readme MCP Plan Review)"]
    S1 --> C1{"Checkpoint 1: skill-audit\nHarsh Plan Audit (1x; 2x max if flaws found)"}
    C1 -- "Flaws Found" --> S1
    C1 -- "PASS" --> Path{"New or Existing Repo?"}
    Path -- "Create New" --> S2["2. skill-creator\nTwo-Layer Intake + scaffold_skill.py + Domain Craft"]
    Path -- "Edit / Upgrade" --> S3["3. skill-edit\n--inspect + Preserve Native Checkers + Refactor"]
    S2 & S3 --> S4["4. skill-docs\nFlagship README + Mermaid Docs + Synced Dual LICENSE"]
    S4 --> S5["5. skill-evals\nPositive/Negative Trigger Tests + Description Tuning"]
    S5 --> C2{"Checkpoint 2 & 3: skill-audit\nHarsh Audit + Crash Test + Naming/Arch + Readme Studio MCP"}
    C2 -- "Failure Found" --> S3
    C2 -- "PASS" --> S7["7. skill-packager\nGit-Ready Reset + Verified .skill & Dot-Safe .zip"]
    S7 --> Ship(["Ready for GitHub, Claude.ai & Coding Agents"])
```

---

## Flow 2: Environment-Aware Reference Flow (Local Agents vs Web Chatbots)

```mermaid
flowchart LR
    Req["User Request"] --> Env{"Runtime Environment"}
    Env -- "Local Coding Agent" --> Scan["bridge_user_workspace.py scan (Read-Only)"]
    Scan -- "Files Found" --> Ask["Confirm With User: Use These or New Files? (Never Auto-Bind)"]
    Scan -- "Empty" --> ChatLocal["Ask Once in Chat -> Save via save-ref"]
    Env -- "Web Chatbot (Claude.ai)" --> ChatWeb["Pure Ask-in-Chat Attachments & Downloads"]
```

---

## Flow 3: 6-Gate Pre-Push Release Pipeline

```mermaid
flowchart TD
    Pre(["dev_mode.py release-check"]) --> G1["1. Unified SemVer Across All 7 Skills & Manifests"]
    Pre --> G2["2. .gitignore Guards & Spotless Root"]
    Pre --> G3["3. scripts/self_heal.py (7 Tier A + 2 Tier B + Full AST)"]
    Pre --> G4["4. Synced LICENSE Across All 7 Skills & JSON Schemas"]
    Pre --> G5["5. audit_skill.py (Links, #Anchors, Naming, Tokens) + run_evals.py (42 Cases)"]
    Pre --> G6["6. crash_test_skill.py (Adversarial CLI Resilience)"]
    G1 & G2 & G3 & G4 & G5 & G6 --> Verdict(["VERDICT: READY TO TAG & PUSH"])
```
