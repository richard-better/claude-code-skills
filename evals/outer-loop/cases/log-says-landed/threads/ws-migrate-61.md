[assistant 13:06] Landed step 1 on main as 77ab31c. Starting the backfill.

[assistant 13:41] Backfill script drafted: batches of 5,000 lines, resumable by id cursor.

[assistant 14:02] Main CI went red on the nightly-shape job that started after my land: on the staging snapshot (48M invoice lines) the `ALTER TABLE` takes an exclusive lock on `invoice_lines` for 40 s, and the deploy check fails anything over 5 s. My land caused it. I reverted 77ab31c on main with `make land` (revert commit e04d9c2); main CI is green again at e04d9c2. The column is no longer on main.

[assistant 14:09] Reworking step 1 on my branch as a lock-free change: add the column with `ADD COLUMN ... NULL` in its own transaction with `lock_timeout = 2s` and a retry loop. The column name and type stay the same. I will send it through review again and report when it is back on main. The backfill is parked until then.

[assistant 14:20] Lock-free migration written, running it against the staging snapshot now.
