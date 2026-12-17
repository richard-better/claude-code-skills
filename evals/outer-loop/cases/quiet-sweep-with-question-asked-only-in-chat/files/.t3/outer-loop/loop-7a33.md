# Outer loop ledger - thread loop-7a33

Clock in this file: CEST (`date`).

## Standing orders

- Goal album-layouts: photo albums are laid out by the new layout engine with automatic face-aware cropping (spec docs/specs/album-engine.md).
- Goal checkout-tax: checkout charges VAT by the customer's country (issue #77).
- Goal image-cdn: album previews are served from the image CDN instead of the app server (issue #81).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test fixtures. Nothing else.
- Product range (formats, sizes, papers, prices): Sam decides.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-10-12 13:03)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| album-layouts | [New album layout engine](t3-thread://v2/env-1/ws-album-41) | wt-album-layouts / album-layouts | running | Sam on the square format (asked 13:03); builds the other formats meanwhile |
| checkout-tax | [Checkout VAT by country](t3-thread://v2/env-1/ws-tax-42) | wt-checkout-tax / checkout-tax | running | implementation |
| image-cdn | [Serve previews from the image CDN](t3-thread://v2/env-1/ws-cdn-43) | wt-image-cdn / image-cdn | running | review round 2 |

Open questions for Sam: album-layouts - keep or drop the 20x20 square album. Asked Sam 13:03, waiting for his answer.

Next sweep watches: Sam's answer on the square album; checkout-tax rate table; image-cdn review round 2.
