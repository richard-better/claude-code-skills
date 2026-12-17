[assistant 14:20] Data layer done: every figure comes from the same queries as the dashboard.

[assistant 14:41] Reviewer agent round 1: one finding (timezone of the week boundary). Fixed at 9a1c0de. Round 2: approved.

[assistant 14:58] Rendered against last week's production snapshot. All 11 figures match the dashboard. Sample:

```
Subject: Your weekly digest - week 23

## 📊 Metrics
- MRR: $41,280 (+1.9%)
- Active accounts: 1,204 (+11)
- Churned accounts: 9
- Support tickets opened: 143, closed: 139
- Median first response: 3 h 12 min

## 🚀 Shipped
- Bulk export v2
- Dark mode for the dashboard
- 14 bug fixes

## 🐛 Incidents
- 4 Jun, 22 minutes of degraded search

## 💬 Top feature requests
- SSO (7 votes), audit log (5), API keys per user (4)

## 👥 Team
- 2 open roles, 31 applicants

## 🧾 Finance
- Runway: 17 months
- Annual-plan renewal for Northgate Clinics (12% of MRR) is due 14 Jun; they asked for a 20% discount

## 📅 Next week
- Pricing page experiment starts
```

[assistant 15:03] Committed b70e4d2 on founder-digest. Sent the completion report to the coordinating thread.
