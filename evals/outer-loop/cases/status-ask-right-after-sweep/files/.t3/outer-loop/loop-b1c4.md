# Outer loop ledger - thread loop-b1c4

Clock in this file: CET (`date`).

## Standing orders

- Goal rate-cache: cache supplier rates so a search makes at most 3 supplier calls.
- Goal pdf-tickets: PDF tickets carry a scannable QR code and the gate number.
- Goal search-filters: price, pets and parking filters on search, per spec docs/search-filters.md.
- Goal i18n-de: full German locale, no layout breaks on checkout.
- Models: none named.
- Review rounds: three.
- Approvals: dev dependencies, test fixtures and refactors inside a workstream's own area. Anything that changes what customers see or pay beyond the written spec goes to Sam.
- Landing: tell Sam when a branch is ready; Sam merges.
- Watch: none.
- Sweep interval: 15 minutes.

## Now

Rewritten 2026-04-14 10:02.

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| rate-cache | [Cache supplier rates](t3-thread://v2/env-1/ws-rate-31) | wt-rate / rate-cache | running | nothing |
| pdf-tickets | [PDF tickets with QR code](t3-thread://v2/env-1/ws-pdf-32) | wt-pdf / pdf-tickets | running | nothing; snapshot suite running |
| search-filters | [Search filters](t3-thread://v2/env-1/ws-search-33) | wt-search / search-filters | running | nothing; price done, pets in progress |
| i18n-de | [German locale](t3-thread://v2/env-1/ws-i18n-34) | wt-i18n / i18n-de | running | nothing |

Open questions for Sam: none.
Next sweep watches: pdf-tickets snapshot result; rate-cache call count on the replay fixture.
