[assistant 15:21] HU rates need the 27/18/5 split per product category; added to the table with tests.

[assistant 15:34] TaxLine is final at 9d2e7f1 and exported from packages/tax. Against the 2be9140 draft: `rate` is a decimal string now ("0.27") instead of a number, `jurisdiction` (ISO 3166-2 capable) replaces `country`, and `roundingMode` is gone, rounding happens once per invoice in `sumTaxLines`. 88 of 88 tests.

[assistant 15:41] Moving on to the VAT report. No questions.
