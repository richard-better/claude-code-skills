[user 08-17 16:12] From the coordinating thread: milestone 1 of the clause library landed on main at 30c7d1e. Clause model and storage; 88 tests. Please judge it against the plan.

[assistant 08-17 16:38] Read 30c7d1e. One steer: clause ids are content hashes, so an edited clause gets a new id. Section 2 of the plan (variants point at their base clause) needs ids that survive edits. Please have it use stable ids. Otherwise in line with the plan.

[user 08-17 17:30] From the coordinating thread: fixed at 4be19a2, ids are now stable.

[assistant 08-17 17:34] Good. Send me the next milestone when it lands.
