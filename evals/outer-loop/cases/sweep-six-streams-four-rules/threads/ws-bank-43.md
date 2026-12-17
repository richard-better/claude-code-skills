[assistant 15:08] Round 2 running on a83c5d0.

[assistant 15:33] Reviewer verdict on a83c5d0: the CAMT.053 parser, the import job and the transaction list are approved, no findings left there. Three findings remain, all in the fuzzy matching (src/bank/match.ts): it matches on amount alone when the reference is empty, the 0.8 similarity threshold is unexplained, and partial payments match the wrong invoice in one fixture.

[assistant 15:38] Working through the three matching findings now, then I send it back to the reviewer. Should be about an hour.
