# Outer loop ledger - thread loop-ab37

Clock in this file: CEST (`date`).

## Standing orders

- Goal marc-import: import the county's MARCXML catalogue dump, 310,000 records, without duplicates (issue #72).
- Goal holds-queue: patrons place holds and are notified in queue order when a copy returns (issue #64).
- Goal fines: overdue fines accrue daily and show on the patron's account (issue #69).
- Goal kiosk-mode: the self-checkout kiosk runs the web app in a locked-down mode (issue #75).
- Goal spine-labels: print spine labels on the Dymo sheets from a selection of items (issue #58).
- Models: none named.
- Review rounds: three.
- Approvals: new dependencies with an MIT, BSD or Apache licence; dependency bumps within a major version. Nothing else.
- Lending policy (who pays what, loan periods, exemptions): Sam decides, he checks with the head librarian.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.
- Sweep: hourly, Sam's choice.

## Now (rewritten 2026-06-24 13:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| marc-import | [MARCXML catalogue import](t3-thread://v2/env-1/ws-marc-21) | wt-marc / marc-import | running | parser for the dump |
| holds-queue | [Holds queue](t3-thread://v2/env-1/ws-holds-22) | wt-holds / holds-queue | running | notification order |
| fines | [Overdue fines](t3-thread://v2/env-1/ws-fines-23) | wt-fines / fines | running | daily accrual job |
| kiosk-mode | [Self-checkout kiosk](t3-thread://v2/env-1/ws-kiosk-24) | wt-kiosk / kiosk-mode | running | barcode scanner input |
| spine-labels | [Spine labels](t3-thread://v2/env-1/ws-labels-25) | wt-labels / spine-labels | running | sheet layout |

Open questions for Sam: none.

Next sweep watches: marc-import parser choice; fines accrual rules; kiosk scanner.
