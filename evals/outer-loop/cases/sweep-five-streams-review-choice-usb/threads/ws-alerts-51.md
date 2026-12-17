[assistant 10:14] Rule editor screen done: add, edit, delete, with the "for how long" field in minutes. Component tests added.

[assistant 10:26] Full suite: 313 of 313. Started the API and the web app, created a rule "pH below 5.5 for 10 minutes" on the demo sensor, replayed yesterday's readings: the alert fired once at 03:42 and did not flap. Screenshot of the alert in the feed saved to docs/evidence/alert-rules-fired.png.

[assistant 10:41] Done. Threshold rules with hysteresis and the rule editor. Branch alert-rules, commit b7e41d9 (7 files, +673 -6).

Evidence:
- Replay of yesterday's readings on the demo sensor: one alert at 03:42, no flapping (docs/evidence/alert-rules-fired.png).
- `pnpm test`: 313 of 313, 61 of them new.
- CI run #402 on the branch: green.
- Review: two passes with the review checklist on the full diff. Pass 1 found a missing index on `alert_rules.sensor_id` and an off-by-one in the "for how long" window, both fixed in b7e41d9. Pass 2, which I did after the fixes with the diff re-read top to bottom: approve, no findings.

Worktree wt-alerts can go once this lands. Ready for Sam to merge.
