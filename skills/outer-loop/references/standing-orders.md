# Standing orders

Record the user's intent and delegated authority in the ledger:

- **Goal.** Per workstream, record the user's intended outcome and how to verify it.
- **Models.** The models for workstreams, if the user names them, and a
  fallback for each. When a model becomes unavailable, move its work to the
  fallback and tell the user.
- **Review rounds.** How many fix-and-review rounds a change gets before you
  cut its scope or escalate. Three unless the user sets another number.
- **Approvals.** What you may approve on the user's behalf when a workstream
  asks, with any limit the user sets.
- **Landing.** How the user wants finished work to land, if they say.
- **Watch.** Signals that may start a workstream on their own, such as red CI
  on the default branch or a new issue with a given label. Only if the user
  grants it.

This step is complete when every workstream has a goal and you have written
down every order, with "none" for authority the user did not grant. Ask only
about orders whose answer changes what you launch.
