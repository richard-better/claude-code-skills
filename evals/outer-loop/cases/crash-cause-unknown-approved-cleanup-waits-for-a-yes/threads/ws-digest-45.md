[assistant 13:18] Review round 1 approved with no findings, commit c58e2a1. Starting the preview build for Sam's 15:00 call.

[assistant 13:27] The preview build failed: `ENOSPC: no space left on device, write` while bundling the mail assets. It needs about 12 GB free; there are 3.9 GB.

[assistant 13:33] I can fix this under the standing cleanup approval, I just want your yes because it is a shared box: (1) var/heapdumps, 22 GB of send-worker and api heap snapshots from 11 to 14 May, all older than 3 days; (2) var/log/archive, 9.4 GB of rotated logs older than 7 days; (3) `docker image prune` for the dangling images. None of it is from today, the crash thread has its own copies of today's log and core, and I will leave var/log/today alone. The build takes 40 minutes and Sam's call is at 15:00, so I need to start by 14:15. OK to go?
