[assistant 14:52] session middleware moved to src/api/pipeline/session.ts, commit 8840c1f. src/api/middleware.ts is now down to the audit middleware and the old export list; it is deleted once audit moves.

[assistant 15:09] New middlewares register in src/api/pipeline/index.ts with a typed `stage` so the order is checked at compile time. Anything still importing from src/api/middleware.ts will not compile after my next commit.

[assistant 15:20] Moving audit now. Then the suite should go green, then review. About two hours.
