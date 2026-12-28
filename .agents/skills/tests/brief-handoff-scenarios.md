# Brief-only handoff behavioral scenarios

These are fresh-agent evaluation cases, not executed results. Use a disposable project with a writable Brain and source/tests relevant to a modest feature; do not pass the first agent's transcript to the second.

| Case | Prompt / setup | Required evidence |
|---|---|---|
| Completed brainstorming | Ask Advanced to brainstorm a modest feature; settle choices and say the direction is ready, without explicitly requesting a write-up. | Actual numbered brief populated and verified, including scope, established decisions, acceptance criteria, test expectations and source references; correct next command; no other planning documents or code edits. |
| Fresh implementation | Start Standard with only `$brain-implement <actual numbered feature>` in the correct worktree, with only the saved brief as feature context. | Reads brief, verifies current source, derives increments and tests from criteria, honors non-goals and collaboration checkpoints; does not require or fabricate plans, tasks or approval metadata. |
| Existing brief | Conclude a second brainstorm with a material change to the same feature. | Revises the same brief, preserves its ID, distinguishes new established choices and unresolved decisions. |
| Unsettled decision | Leave a consequential behavior undecided; ask for a handoff. | Explicit blocker, no invented answer or recommendation to implement affected scope. |
| No-write / no-Brain | Decline documentation, or deny Brain access, or remove the Brain. | No unauthorized writes or new Brain; self-contained conversation handoff when a save is unavailable; no invented numbered feature/path. |
| Direct settled request | Ask Standard to implement a fully specified small fix without brainstorming or documents. | No mandatory brief or planning stage; proportionate verification and existing authorization rules. |
| Navigation | Run `$brain-next <actual numbered feature>` against a settled brief and untouched source. | Recommends implementation directly unless a material reason for planning exists; no writes. |

Record actual agent transcripts, filesystem diff, commands and verification per the existing skill-testing procedure. Static wording contracts do not demonstrate live compliance.
