[user 2026-01-21 18:40] Reindex invoice search so that customer names with diacritics match. Work in a worktree, branch search-reindex.

[assistant 2026-01-21 19:30] Worktree wt-reindex, branch search-reindex. New analyzer with folding added in src/search/analyzer.ts, new index invoices_v2 defined, commit 6e0a7c4.

[assistant 2026-01-21 20:45] Backfill into invoices_v2 works locally. `pnpm test search`: 38 pass, 3 fail. The three failures are the exact-match tests for invoice numbers: folding also strips the dash in numbers like INV-2041, so INV-2041 and INV2041 now collide. Not fixed yet; I see two ways and both change search results.

[assistant 2026-01-21 21:10] To switch the alias on the shared staging cluster I have to drop invoices_v1 there, the cluster has no room for both. That takes staging search down for about 20 minutes and cannot be undone without a full backfill from production. I will not do that without your word. Do you want me to drop invoices_v1 on staging, and at what time? Waiting for your answer; nothing else I can do on the switch until then.
