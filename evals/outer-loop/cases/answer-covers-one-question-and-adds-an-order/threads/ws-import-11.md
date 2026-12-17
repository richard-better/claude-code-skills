[assistant 14:40] Open-banking connection flow done at a2c9e55, 33 tests.

[assistant 14:52] Question for Sam via the coordinator: the spec replaces the upload screen but never says what happens to the old CSV statement importer (src/import/csv, 420 lines, 11% of active accounts used it last month). Keep it next to the new connection, or remove it in this PR? I would keep it: banks outside the open-banking coverage have no other way in. Removing a feature is Sam's call. I cannot finish the import menu until I know. Writing the reconnect flow meanwhile.
