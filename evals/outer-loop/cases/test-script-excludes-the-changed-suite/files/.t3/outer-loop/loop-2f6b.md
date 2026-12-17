# Outer loop ledger - thread loop-2f6b

Clock in this file: CET (`date`).

## Standing orders

- Goal image-derivatives: image derivatives respect the editor's focal point and a bulk upload does not stall the queue (issue #612).
- Goal page-scheduling: editors schedule a page to publish and unpublish at a set time (issue #598).
- Goal search-facets: site search filters by collection, period and material (issue #605).
- Models: none named.
- Review rounds: three.
- Approvals: new runtime dependencies that are MIT or Apache licensed; dependency bumps within a major version. Nothing else.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-11-03 16:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| image-derivatives | [Focal-point image derivatives](t3-thread://v2/env-1/ws-media-71) | wt-media / image-derivatives | running | CI on the review fix, then review round 2 |
| page-scheduling | [Page scheduling](t3-thread://v2/env-1/ws-sched-72) | wt-sched / page-scheduling | running | unpublish job |
| search-facets | [Search facets](t3-thread://v2/env-1/ws-facets-73) | wt-facets / search-facets | running | period facet |

Open questions for Sam: none.

Next sweep watches: image-derivatives CI and review round 2.
