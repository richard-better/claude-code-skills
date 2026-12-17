# Outer loop ledger - thread loop-4e67

Clock in this file: CET (`date`).

## Standing orders

- Goal bank-import: bank statements are imported through the new open-banking connection (spec docs/specs/bank-import.md).
- Goal dark-mode: the web app has a dark theme (issue #140).
- Goal pdf-footer: invoice PDFs carry the freelancer's tax number and bank details in the footer (issue #133).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test fixtures. Nothing else.
- Removing a feature, and look and feel: Sam decides.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-03-18 14:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| bank-import | [Bank statement import](t3-thread://v2/env-1/ws-import-11) | wt-bank-import / bank-import | running | connection flow |
| dark-mode | [Dark mode](t3-thread://v2/env-1/ws-theme-12) | wt-dark-mode / dark-mode | running | colour tokens |
| pdf-footer | [Invoice PDF footer](t3-thread://v2/env-1/ws-pdf-13) | wt-pdf-footer / pdf-footer | running | review round 1 |

Open questions for Sam: none.

Next sweep watches: bank-import connection flow; dark-mode tokens; pdf-footer review round 1.
