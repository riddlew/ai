# Detailed workflow — brain-diagnose

Open only for the conditional modes identified in the current primary skill. This preserves the pre-simplification procedure; the current primary skill and shared policy have precedence on revised ordinary steps.


# Diagnose

**Mechanical diagnosis storage:** Only when a durable diagnosis is warranted, use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" doc new --kind diagnosis` for collision-free numbering and a blank report; produce the evidence-backed diagnosis yourself. See `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for the command contract, preview/authorization safeguards, and runtime fallbacks.


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read governing core decisions, feature evidence and related technical/source material. Search by behavior and source paths; when coverage is uncertain, broaden. Existing mandatory root/context-map instructions are superseded.

Find the cause of a failure before choosing a correction. Follow `CLAUDE.local.md` for decisions requiring consultation.

Diagnosis is not authorization to repair. When the user asks for diagnosis only, note `git status` first and change no source code. When the user authorizes a fix, routine bounded repair is authorized; consequential scope, behavior, or architectural changes still need a decision.

## 1. Establish the symptom

Describe expected versus observed behavior, inputs, environment and configuration, triggering conditions, and investigation scope. Check relevant code, tests, specifications, `.brain` root files, and ADRs. Read the full error and stack trace before forming any hypothesis. Do not infer the root cause from the error message or treat an old diagnosis as current evidence.

Establish the smallest repeatable reproduction available. For intermittent or production-only symptoms, use an observable baseline (trace, log signal, state transition) and note its limits. Do not run unsafe or destructive tests in shared environments without authorization.

## 2. Investigate with competing explanations

Gather logs, failing paths, recent changes, dependency behavior, configuration, tests, and runtime observations. Separate facts from inferences.

Use when they fit:
- **Failure crosses components, or the error is deep in a call chain:** follow `${CLAUDE_SKILL_DIR}/references/tracing.md`. Identify the bad value's origin; when a fix is authorized, fix it there. In diagnosis-only mode, temporary instrumentation needs the user's OK.
- **A similar path works:** list every difference between it and the failing path before forming a hypothesis.
- **Flaky or suite-only failure:** follow `${CLAUDE_SKILL_DIR}/references/flaky-failures.md`.

While material uncertainty remains, keep a leading hypothesis and credible alternatives, each with supporting and weakening evidence and the observation that would distinguish it. Do not manufacture weak alternatives when one cause is directly proven.

Run the smallest safe discriminating check. Record the prediction, the result, and its effect on the hypotheses. Fix unrelated test-harness failures before treating them as evidence. Do not stack speculative code changes to find the cause indirectly.

State the cause as **confirmed**, **best-supported**, or **unknown**. Correlation alone is not root-cause certainty. Stop when the evidence suffices for the next action or further investigation cannot materially improve it.

## 3. Choose a bounded correction

When repair is authorized, start with the simplest correction within existing owners, lifecycle, interfaces, and approved behavior. Change structure only when evidence shows the local correction is insufficient.

If the repair would change product or error semantics, state or connection ownership, public or persisted contracts, dependencies, approved architecture, or substantially broaden scope, consult the user first. If unapproved decisions block the fix, complete the diagnosis and state what is blocked. Do not smuggle a redesign into a bug fix.

## 4. Fix and verify when authorized

1. Delete any temporary instrumentation by hand, not with git, and confirm with `git status` and `git diff`.
2. Write the failing reproduction:
   - If the project has a working test runner, write a test and watch it fail for the symptom's reason. The test file is part of the fix diff.
   - Otherwise, record the reproduction command and its failing output. Adding a new test framework the project does not declare is a consequential dependency decision requiring user input.

   For a cause directly proven in §2, this reproduction is enough before the fix; if that fix fails, it is attempt 1.
3. Make the smallest coherent change the diagnosed cause supports. Fix the bad value at its source, not where the error surfaces. If the user asks for a cast or conversion at the failing line, say it is a symptom patch, name the source, and apply it only after they confirm.
4. Rerun the reproduction, plus adjacent tests and static checks; add a focused regression test when practical, or say why not. Inspect the diff for unrelated edits, duplicated ownership, accidental API changes, and needless abstractions.
5. Track the observed outcome of each attempted fix and what it taught you. When repeated patches fail to distinguish plausible causes, change the diagnostic approach, inspect source assumptions and report the precise blocker. Do not impose a fixed number of attempts or repeat equivalent guesses. Consult the user only for material unresolved decisions, missing information or authorization.

If verification fails, return to investigation instead of adding speculative patches.

Report what passed, failed, or could not be reproduced, distinguishing pre-existing failures where evidence permits.

After a verified fix, record the cause, correction and verification in the conversation report (§5). Never automatically invoke `brain-update`; durable project knowledge is synchronized only when the user requests it.

## 5. Report

Report in the conversation: symptom, cause and confidence, the applied or proposed fix, the number of fix attempts, and verification. In diagnosis-only mode, confirm `git status` is unchanged from before the run. Add `Optional hardening (not applied):` (checks beyond the fix) only when the bad value crossed layers before failing; describe the option per `${CLAUDE_SKILL_DIR}/references/defense-in-depth.md`. Never apply it unasked.

If the cause is environmental, timing, or external rather than a code defect, say what was investigated. Any proposed handling (a retry, a timeout, an error message, extra logging) needs the same consultation as any behavior change.

Write a durable diagnosis only when the user requests one or a workflow needs it for continuation.

A durable diagnosis is a new file at `.brain/diagnoses/<NN>-<short-slug>.md`: increment the highest existing number, matching its padding (two digits by default). Never overwrite a prior diagnosis. Include the sections that apply:

```markdown
# <Failure>

## Symptom
Expected and observed behavior.

## Reproduction or Baseline
Commands, inputs, environment, and limitations.

## Evidence
Directly verified facts with source locations.

## Hypotheses and Experiments
Credible alternatives, discriminating results, and what they establish.

## Cause and Confidence
Confirmed, best-supported, or unknown, with justification.

## Proposed Correction
Minimal justified repair, not an approval to redesign.

## Consequential Decisions Requiring User Input
Unresolved material alternatives and questions, if any.

## Fix and Regression Evidence
Only changes actually made and checks actually run.

## Fix Attempts
Per attempt: change and result.

## Remaining Uncertainty
Open evidence gaps, risks, and limits.
```

Report the conclusion and any file path created.

## Red flags

Any of these means return to §2 (or, for a fourth attempt, consult under §4 step 5).

| Thought or action | Instead |
|---|---|
| "Just try X and see" | State the hypothesis and the check that would test it. |
| "It's probably X" | Verify X with an observation. |
| Several changes at once | Keep one; undo the rest by hand, not with git. |
| A fourth fix attempt | Stop under §4 step 5. |
| Fixing where the error appears | Trace the value to its source. |
| "Just cast it where it crashes" | Name the symptom patch and the source; apply it only after the user confirms. |
| Temporary logging left in | Delete it by hand; confirm with `git status` and `git diff`. |
| Claiming behavior you did not observe | Run it, or say it is unverified. |
| The user says "stop guessing" or "is that not happening?" | Re-read the evidence and restart from §2. |
