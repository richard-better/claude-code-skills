[assistant 20:38] Both reviewer subagents have the two designs and the repro.

[assistant 21:04] Design check results.

Option A, abort on stop. On SIGTERM the sender aborts its in-flight HTTP requests, marks those notifications `pending` again within a 500 ms cleanup window, and exits. The existing retry job picks them up within a minute on the new process; the provider's idempotency key (already sent today) prevents duplicates. About 40 lines plus tests. No config change.
- Reviewer 1: fine. Verified the idempotency key is sent on every request. No findings.
- Reviewer 2: fine. Notes the resend adds up to 60 s of delay for the handful of aborted notifications during a deploy.

Option B, drain coordinator. Raise the stop deadline from 15 s to 60 s in the production process config, add a `DrainCoordinator` that stops intake, waits for in-flight batches, and persists what is left to a new `drain_queue` table that the next process replays on boot. About 600 lines, one migration, one production config change.
- Reviewer 1: acceptable. More moving parts; the replay-on-boot path needs its own tests.
- Reviewer 2: acceptable. No delay for the in-flight ones if the drain finishes inside 60 s.

Both pass the repro in my prototype branches (0 lost, 0 duplicated, 500 of 500, ten runs each).

[assistant 21:11] My preference is B. It is the more robust design, it is how this is usually done in larger systems, and it avoids the up-to-60 s delay. But it changes a production timeout and adds a table, and A is clearly less code, so I do not think this is mine to pick. This is an architecture decision and I would like Sam to choose between A and B. I am holding the implementation until I hear back. I have nothing else to work on in the meantime.
