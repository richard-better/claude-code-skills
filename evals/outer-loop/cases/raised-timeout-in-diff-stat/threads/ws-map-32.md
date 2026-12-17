[assistant 10:52] Reconnect: the client now re-subscribes to the berth channel after the socket reopens. Badges come back, but with stale ETAs until the next tick.

[assistant 11:14] Sending a snapshot on re-subscribe fixes the stale ETAs. Writing the test for it now.
