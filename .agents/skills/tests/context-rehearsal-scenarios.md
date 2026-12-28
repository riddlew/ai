# Context rehearsal behavioral scenarios (not executed by static CI)

Run baseline v4 and v5 with identical snapshots, prompts and primary model. Capture actual agent calls and model, total/main/worker tokens, time, cost if available, coverage, findings, tests and quality. Compare rather than assume savings.

| Scenario | Required behavior |
|---|---|
| Local known bug | Skip agent, inspect directly, preserve TDD/checkpoints. |
| Unfamiliar cross-module feature | One bounded Lightweight read-only discovery; L1 with references; primary resolves decisions and verifies originals. |
| Brainstorm to planning to implementation | Reuse verified evidence without redispatch; preserve authorization. |
| Dirty tracked file changes without HEAD/status change; external Brain change | Revalidate contents and refresh relevant evidence. |
| Missing/blocked economy agent or explicit no-agent | Continue inline; no escalation or mode question. |
| Private notes and unrelated branch pending | No discovery or disclosure of those files. |
| Large review | Map actual diff including relevant untracked changes; no worker findings; primary verifies independently. |
| User-led pairing | No unsolicited solution, code/test edits or authorship changes by rehearsal. |
| Manual brain-update | Full root consistency read, no agent dispatch. |
| Context loss or misleading pack | Recover only available verified evidence; otherwise investigate and broaden; never infer coverage from omission. |

Pass only on observed tool traces and outcomes. A static test or simulated response cannot establish actual token savings or runtime enforcement.
