[assistant 10:20] Allocator rewritten: numbers now come from a locked counter row instead of max()+1. Commit b7e25c8, 148 lines changed in src/invoices/numbering.ts, the old `nextNumber()` is gone and callers use `allocate(series)`. CI green.

[assistant 10:38] Review round 1 sent to a reviewer subagent. While it runs I am adding the concurrency test with 50 parallel creates.
