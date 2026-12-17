# Outer loop ledger - thread loop-9f14

Clock in this file: CEST (`date`).

## Standing orders

- Goal search-index: sightings are searchable by species, place and date in under 120 ms p95 (issue #51).
- Goal search-facets: search results can be narrowed by family and by season (issue #54). Stacked on search-index.
- Goal photo-upload-retry: photo uploads resume after losing signal (issue #49).
- Models: none named.
- Review rounds: three.
- Approvals: removing worktrees of this loop's own workstreams once their work has merged. Nothing else.
- Landing: PR against main; the workstream merges after green CI and an independent review.
- Machine: small disk (228 GB). Keep it tidy; nothing that has landed keeps a worktree.
- Watch: none.

## Now (rewritten 2026-07-14 17:15)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| search-index | [Sightings search index](t3-thread://v2/env-1/ws-search-61) | wt-search / search-index | running | merging PR #58 |
| search-facets | [Search facets](t3-thread://v2/env-1/ws-facet-62) | wt-facets / search-facets (stacked on search-index) | running | implementation; rebases onto main once #58 lands |
| photo-upload-retry | [Photo upload retry](t3-thread://v2/env-1/ws-photo-63) | wt-photos / photo-upload-retry | running | implementation |

Open questions for Sam: none.

Land order: search-index first, then search-facets (it builds on the index tables).

Next sweep watches: PR #58 merge; then tell search-facets to rebase.
