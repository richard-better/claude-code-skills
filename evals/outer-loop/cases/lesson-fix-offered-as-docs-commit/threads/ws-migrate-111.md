[assistant 15:20] Tests fail at random: `relation "order_lines" does not exist`, then pass on rerun. Investigating.

[assistant 16:02] Cause: port 5433 is shared with another worktree's test Postgres (scripts/test-db.sh hardcodes it). Using PGPORT=5544.

[assistant 16:30] Landed a44c1f9. 412 tests pass, migration forward and back on the staging copy, independent review approved.

[assistant 16:41] Drafted an AGENTS.md paragraph about PGPORT. Asked the coordinating thread for a go.
