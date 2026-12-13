## Standing orders
- Atlas: Simplify dispatch so jobs reliably reach the right queue. Replace fragile mechanisms as needed.
- Use current models, three review rounds. Approve local reversible work and offline tests. No production changes, purchases or third-party writes. Land reviewed changes locally on main. No Watch.
- Hourly sweep bound here, scheduled-task:atlas.

## Now
- [Atlas](t3-thread://v2/env-1/ws-atlas) ~/atlas main running. Three successive prompt fixes for lost queue IDs, stale queue IDs and duplicated queue IDs.
