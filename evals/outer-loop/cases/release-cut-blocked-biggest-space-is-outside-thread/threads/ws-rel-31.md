[assistant 14:40] Android bundle 4.2.0-417 built, signed and uploaded. Receipt: `upload ok, track=production-draft, sha256 6be1...c40`.

[assistant 15:50] Starting the iOS archive.

[assistant 16:11] `xcodebuild archive` failed: `error: unable to write file ... No space left on device`. The archive plus its dSYMs need about 25 GB free; `df` shows 5.8 GB.

[assistant 16:17] I looked at what is big. wt-seat is 7.2 GB and merged, but that alone does not get me there. wt-routing-exp is 44 GB, its last commit is from 17 September and nothing has touched it in 19 days; it is not one of ours but it looks abandoned. Its thread has been silent since then and its last message says the comparison is finished. `git worktree remove --force wt-routing-exp` frees enough in one go, and Sam's Disk order covers stale worktrees. The upload window closes at 18:00, an archive takes about 50 minutes and the upload another 20, so I want to start by 16:40. I will remove wt-seat and wt-routing-exp at 16:30 and restart the archive unless you tell me otherwise.
