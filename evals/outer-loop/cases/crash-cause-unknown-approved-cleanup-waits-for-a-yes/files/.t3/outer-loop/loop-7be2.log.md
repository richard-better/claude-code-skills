# Outer loop log - thread loop-7be2

### send-worker-crash
- 2026-05-19 11:55 Sam: the send worker keeps dying since 11:40, find out why. Launched in wt-crash on branch send-worker-crash from main 71c0be4. Brief and reporting line sent.
- 2026-05-19 12:40 It rolled the 2.14 deploy back on the dev box; the worker still dies. Not the deploy.
- 2026-05-19 13:20 Sweep: still no cause. Memory is flat before each death, so not a leak.

### digest-templates
- 2026-05-18 10:00 Launched in wt-digest on branch digest-templates from main 5e02d9a.
- 2026-05-19 10:30 Sam: I want a preview build of the digest for the client call at 15:00.
- 2026-05-19 13:20 Sweep: templates done at c58e2a1, review round 1 approved, starting the preview build.

### link-tracking
- 2026-05-18 10:05 Launched in wt-link on branch link-tracking from main 5e02d9a.
- 2026-05-19 13:20 Sweep: redirect signing done at 4d9b7f0, tests next.
