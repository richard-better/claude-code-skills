# Outer loop log - thread loop-58f0

### payment-reminders
- 2026-09-02 09:30 Launched in wt-reminders on branch payment-reminders from main e41b7d2. Brief and reporting line sent. Its plan touches src/mail/reminders.ts, src/jobs/overdue.ts, src/api/routes/invoices.ts (one new field).
- 2026-09-03 10:45 Sweep: 7-day reminder works against the mail fixture (0c9a3f1), 21-day next.

### gapless-numbering
- 2026-09-02 09:35 Launched in wt-gapless on branch gapless-numbering from main e41b7d2. Brief and reporting line sent. Its plan touches src/invoices/numbering.ts (rewrite of the allocator), src/db/queries/counters.ts, test/invoices/numbering.test.ts.
- 2026-09-03 10:45 Sweep: allocator rewritten at b7e25c8, CI green, review round 1 out.

### pdf-letter-size
- 2026-09-02 09:40 Launched in wt-pdf-a4 on branch pdf-letter-size from main e41b7d2. Its plan touches src/pdf/page.ts, src/pdf/templates/invoice.tsx, src/settings/locale.ts.
- 2026-09-03 10:45 Sweep: page geometry done (3fd8a06), template margins next.

### vat-reverse-charge
- 2026-09-02 09:45 Launched in wt-vat on branch vat-reverse-charge from main e41b7d2. Its plan touches src/tax/vat.ts, src/invoices/totals.ts, src/pdf/templates/invoice.tsx (one note line; agreed with pdf-letter-size that it lands second).
- 2026-09-03 10:45 Sweep: rate lookup done (91a6e4d), totals next.
