[assistant 12:31] Review round 1 approved the importer at a90c2d4. Preparing the full dry run: restoring last night's staging copy and clearing the loans tables there.

[assistant 12:52] Staging copy restored. Dry run command: `bin/import-loans --dry-run --source legacy_dump_0916.sql --batch 5000`.

[assistant 12:58] Starting the full dry run against the staging copy now. About 10 minutes for 410k rows at the sample's speed. I will report the row counts and the rejects when it finishes.
