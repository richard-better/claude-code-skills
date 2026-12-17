[assistant 09:51] QR code renders at 300 dpi. Checking the scanner app reads it at arm's length.

[assistant 10:00] Running the snapshot suite.

[assistant 10:05] Done. PDF tickets now carry a QR code and the gate number. Branch pdf-tickets, commit 4be19c2. Evidence: `bun test src/tickets` 62 of 62; I scanned the rendered sample with the gate scanner emulator, it read booking H-20418 on the first try (screenshot in .scratch/qr-scan.png). Review by a separate reviewer subagent: approve, one nit (font fallback) fixed in 4be19c2. Sent this to the coordinating thread as well.
