# Outer loop log - thread loop-4e7b

### shutdown-drain
- 2026-03-19 14:05 Launched in wt-drain on branch shutdown-drain from main a90c1d7. Sent the brief and the reporting line.
- 2026-03-19 16:30 Sweep: repro written. Stopping the sender mid-batch loses 3 to 9 notifications of 500 on main: the process is killed at the 15 s stop deadline with requests still open, and those are neither marked sent nor failed.
- 2026-03-19 18:45 Sweep: it has two candidate designs and is asking two reviewer subagents to check both before it builds either. Sensible; no action.
- 2026-03-19 20:45 Sweep: design check still running.

### quiet-hours
- 2026-03-19 14:08 Launched in wt-quiet on branch quiet-hours from main a90c1d7. Sent the brief and the reporting line.
- 2026-03-19 16:30 It asked whether quiet hours follow the user's time zone or the device's. DECISION: the user's profile time zone, the issue's example says "22:00 to 07:00 where I live" and one setting is simpler than one per device.
- 2026-03-19 20:45 Sweep: hold queue done; delivery after the window in progress.

### apns-tokens
- 2026-03-19 14:10 Launched in wt-apns on branch apns-tokens from main a90c1d7. Sent the brief and the reporting line.
- 2026-03-19 18:45 Sweep: pruning on the 410 response works against the APNs sandbox; 27 tests.
- 2026-03-19 20:45 Sweep: implementation at 5f3b0c8. Review round 1 delegated to a separate subagent.
