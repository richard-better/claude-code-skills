[assistant 14:10] Cell selection across rows is broken in `prosemirror-tables` 1.3.4: known bug, fixed upstream in 1.5.0 (their changelog, issue 211). We pin 1.3.4.

[assistant 14:18] Request: approve bumping `prosemirror-tables` 1.3.4 -> 1.5.0. Same major version, no API changes we use; I ran the editor tests on the bump locally, 96 of 96. The project rule says to ask before changing dependencies, so I am asking. Waiting for the answer before I commit the lockfile; working on column resize meanwhile.
