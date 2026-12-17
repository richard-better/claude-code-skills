[assistant 15:02 UTC] Review round 1: two issues, both valid. Fixing.

[assistant 15:21 UTC] While adding the re-import test I saw `make bench` never clears the cache between runs; only `make bench-cold` does. My 380 ms was warm. Cold at 5be2c10: 902, 910, 921 ms.

[assistant 15:38 UTC] Precompute now also covers the first request after import (it was lazily built on the first hit, which is the cold request). e07a9d3. `make bench-cold`, 3 runs: 338, 341, 345 ms. `make bench` (warm): 94, 95, 97 ms.

[assistant 15:47 UTC] Review round 2 by a separate reviewer subagent on e07a9d3: approve. Tests 207 of 207, none changed. PR #212 opened.

[assistant 15:51 UTC] Sent the completion report with the correction to the coordinating thread.
