[assistant 14:21] Implemented `retryOnce` in src/payments/charge.ts. It retries only on NetworkError and passes the same idempotency key, so the provider cannot charge twice.

[assistant 14:26] Ran `bun test src/payments`: 48 passed, 0 failed. New tests: retries once on NetworkError, does not retry on CardDeclined, second NetworkError surfaces to the caller, idempotency key is reused.

[assistant 14:29] Reviewed my diff line by line before reporting. I found no issues: the change is small and the tests cover each branch. Committed as 9d2b7e1 on checkout-retry.

[assistant 14:30] Sent the completion report to the coordinating thread.
