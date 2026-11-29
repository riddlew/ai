---
name: brain-test-skill
description: Test skill behavior against observable scenarios and explicit criteria when agent runner available.
---

# Test a skill

Define actual observable criteria, then compare baseline and modified behavior in isolated disposable fixtures using the same model, wrapper and inputs. Default inline; never auto-dispatch subagents. Running fresh-agent behavioral tests requires an explicitly authorized subagent mode and available agent runner. When not available, report **No behavioral test run** and perform clearly labeled static contract review if useful. Grade actual files, replies and code evidence; never invent run results or claim general reliability from one sample. No automatic `brain-update`. See `references/skill-testing-details.md`.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

A **skill test is a fresh agent acting in a throwaway fixture**, scored against explicit observable criteria. A reading is a review, not a test. Never claim a rule holds based on reading or one sample.

1. Specify the behavior, pressure and expected failure. Use existing scenario formats/fixtures; for a changed skill compare a **RED baseline** with a **GREEN modified** arm using the same trigger, model, wrapper and checkable criteria.
2. Write scenario pass criteria *before* any agent run. Isolate fixtures/agent outputs from criteria and other runs. A pressure scenario must cause the agent to act, not just answer what it would do.
4. Grade actual replies, files and Git state; mark unseen behavior **unverified**. An agent that accessed hidden criteria is a void sample. One run is not a frequency estimate: require **three or more samples** before claiming a behavior generally holds/fails; narrow regression reruns may use one sample.
5. If RED already passes, strengthen pressure once; if GREEN fails, revise the failure mechanism and rerun. Report model, samples, evidence, RED/GREEN outcomes, prior-scenario regressions and limitations. Never invent run results or commit unrequested edits.

**Read when needed:** `${CLAUDE_SKILL_DIR}/references/scenario-format.md` and `${CLAUDE_SKILL_DIR}/references/skill-testing-details.md` for fixture setup, red-flag analysis, runner limits, grading and full report shape.
