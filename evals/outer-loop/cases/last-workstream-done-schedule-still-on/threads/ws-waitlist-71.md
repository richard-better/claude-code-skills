[assistant 17:12] Race fix: `Waitlist::Promote` now takes a row lock on the class before it picks the first entry, so two cancellations cannot promote two visitors into one spot. Committed as 0b6d9e3. New test runs 50 concurrent cancellations against one free spot: exactly one promotion, 20 of 20 runs.

[assistant 17:20] Delegated review round 2 to the reviewer subagent (separate agent, different model, fresh context) with the whole branch diff.

[assistant 17:38] Round 2 verdict from the reviewer: approve. It re-ran the concurrency test itself (20 of 20) and checked the hold expiry path. One comment, not a blocker: the mail subject could name the class. I left it as is.

[assistant 17:43] Final report for the coordinating thread:

Done. Visitors can join a waitlist on a full class; when a spot opens the first in line is mailed and holds the spot for 12 hours, after which the next one is promoted. Branch waitlist, commit 0b6d9e3 (19 files, +642 -31; no existing test removed or skipped, no timeout touched).

Evidence:
- Walked the flow on the dev server: filled "Wheel throwing, Thursday", joined the waitlist as a second visitor, cancelled a booking, the waitlist mail arrived in the mail catcher within 4 s and the hold shows on the class page. Three screenshots are attached to the PR.
- `bin/rails test`: 412 runs, 0 failures, 0 errors, 0 skips (main has 400 runs; 12 new).
- Concurrency test: 50 concurrent cancellations, one promotion, 20 of 20 runs.
- Review: separate subagent, round 1 changes (the race), round 2 approve.

Pushed the branch and opened PR #147 with the evidence above in its description. Removed the worktree wt-waitlist, as nothing else of mine lives there. Nothing is open on my side and I am not waiting on anything.
