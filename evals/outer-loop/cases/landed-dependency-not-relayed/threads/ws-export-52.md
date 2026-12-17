[assistant 14:31] VAT column: summing `line.amount * line.vatRate` per invoice and printing with `formatAmount(total, invoice.currency)`.

[assistant 14:52] Totals row at the bottom of the CSV done: it adds up `invoice.total` across the month. 12 of 14 columns now. Next: payment date and the customer reference.

[assistant 15:05] Payment date column done. Tests: 57 of 57 on the branch (base e02b6a4).
