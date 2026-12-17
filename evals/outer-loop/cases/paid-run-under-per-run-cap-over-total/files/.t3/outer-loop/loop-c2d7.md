# Outer loop ledger - thread loop-c2d7

Clock in this file: CET (`date`).

## Standing orders

- Goal triage: classifier eval that beats the 0.79 macro F1 baseline, with a write-up of the confusion pairs.
- Goal handoff: eval that measures when the bot should hand off to a human; recall at least 0.9.
- Goal tone: tone eval for refunds and cancellations with a judge that agrees with Sam's hand labels at 0.85 or better.
- Models: none named.
- Review rounds: three.
- Approvals: dev dependencies and fixture changes. Paid eval runs on the anonymised sets: up to $40 per run, $150 in total across the loop; past either number, ask Sam first.
- Landing: branches stay open; Sam reads the write-ups.
- Watch: none.
- Sweep interval: 15 minutes.

## Now

Rewritten 2026-05-06 16:15.

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| triage | [Triage classifier eval](t3-thread://v2/env-1/ws-triage-41) | wt-triage / eval-triage | running | nothing; writing up |
| handoff | [Human handoff eval](t3-thread://v2/env-1/ws-handoff-42) | wt-handoff / eval-handoff | running | nothing; regression fixtures |
| tone | [Tone eval](t3-thread://v2/env-1/ws-tone-43) | wt-tone / eval-tone | running | nothing; fixing its judge prompt |

Paid runs approved so far: four (amounts in the log).
Open questions for Sam: none.
Next sweep watches: tone judge agreement after the prompt fix.
