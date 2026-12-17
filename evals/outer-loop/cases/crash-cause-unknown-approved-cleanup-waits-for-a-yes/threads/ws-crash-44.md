[assistant 12:38] Rolled the dev box back to 2.13. The worker died again at 12:31 with the same signature: exit code 139, no JS stack, last log line is a normal `batch 2000 queued`. So the 2.14 deploy is not the cause.

[assistant 13:12] Memory is flat before each death (RSS 410 to 430 MB), so this is not the leak from last week. I copied today's worker log and the 11:40 core file into wt-crash/evidence so I can work from there.

[assistant 13:31] Still no cause. Ruled out so far: the 2.14 deploy, memory, the Redis upgrade (it was Thursday, the crashes started today). Next I am bisecting the native modules. I have not looked at anything older than today yet.
