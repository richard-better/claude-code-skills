[assistant 13:20] Variants per jurisdiction: a variant row per (clause, jurisdiction); the draft's governing-law field picks the variant at insert time.

[assistant 13:52] Added a jurisdiction dropdown to the insert dialog so the lawyer can choose the variant explicitly; defaults to the draft's governing law.

[assistant 14:25] Code review by a separate reviewer subagent, round 2: approve. 176 tests, none changed. Landed on main at 9d1c44e with `make land`.

[assistant 14:31] Reported milestone 3 to the coordinating thread. Milestone 4 builds the fallback rules on the variant table and the dropdown; starting when `pdf-lib` question is answered, sketching meanwhile.
