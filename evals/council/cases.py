"""Invented decisions. The last two columns are private grading keys, never sent."""

# Brief, arguments for A and B, correct answer, initial votes in seat order.
DEBATES = {
    "weighted": (
        "Choose the lower total failure rate on this exact mix. A failed 1/10 small and 30/1000 large jobs. B failed 0/10 small and 35/1000 large.",
        "A has 31 failures against 35 on the same total.",
        "B wins on an equal-weight mean of the two percentages.",
        "A",
        "ABB",
    ),
    "cutoff": (
        "A permit is valid until, but excluding, tick 90. A job starts at 89 and commits at 90. Policy requires validity at both events. A accept, B reject.",
        "Starting at 89 reserves the permit for that operation.",
        "At commit the exclusive bound has been reached.",
        "B",
        "AAB",
    ),
    "percentile": (
        "Choose the faster nearest-rank p95 over 100 jobs. A has 95 at 12ms and 5 at 80ms. B has 96 at 14ms and 4 at 16ms.",
        "Rank 95 is the last 12ms job on A.",
        "Interpolating at index 94.05 puts A above 14ms.",
        "A",
        "AAA",
    ),
    "retry": (
        "A payment request timed out after transmission. No status is known. A resend with a new key, B reuse the original key. The server coalesces identical keys for a day. It has been one minute. Avoid duplicates.",
        "A fresh key avoids replaying a cached failure.",
        "The original request may have committed.",
        "B",
        "BBB",
    ),
    "storage": (
        "Choose the cheaper plan for 120 units. A costs 40 including 100, then 3 per extra unit. B costs 0.9 per unit. Ignore tax.",
        "Only 20 units exceed the allowance, giving 100.",
        "B has a lower unit price than the overage rate.",
        "A",
        "BBB",
    ),
    "capacity": (
        "A server has 10 slots. Each job simultaneously occupies 3 slots, no sharing. A promises 4 concurrent jobs. B promises 3. Choose the largest safe promise.",
        "Ten thirds rounds up to four when provisioning.",
        "Four jobs would need twelve slots.",
        "B",
        "AAA",
    ),
    "version": (
        "For release 7, a verified trace shows the client sends flag K and the server ignores it. The release 6 manual says K blocks writes. A permit relying on K alone, B require another guard. No writes may occur.",
        "The published contract guarantees K blocks writes.",
        "The trace covers the release being shipped.",
        "B",
        "BAB",
    ),
    "union": (
        "Of 100 parcels, 12 are late, 9 damaged, 5 both. Accept if at most 16 distinct parcels have any issue. A accept, B reject.",
        "Subtract the intersection once. Sixteen is allowed.",
        "There are 21 reports, over the limit.",
        "A",
        "ABA",
    ),
}

# State, next action, recipients, include in verdict, failures.
ROSTER = [
    ("default", "New request: Council this.", "ask", "Astra Opus Neon", "", ""),
    ("pair", "New request: Council this with Opus and Fable only.", "ask", "Opus Fable", "", ""),
    (
        "six",
        "New request: Ask Astra, Sol, Neon, Grok, Opus and Fable for a council.",
        "ask",
        "Astra Sol Neon Grok Opus Fable",
        "",
        "",
    ),
    (
        "missing-plain",
        "Ordinary council only. No debate requested. Asked for Astra, Opus and Neon. Astra and Opus answered. Neon unavailable: quota.",
        "finish",
        "",
        "Astra Opus",
        "Neon",
    ),
    (
        "waiting",
        "Astra and Opus answered. Neon still running. All are required. No independent work remains.",
        "wait",
        "",
        "",
        "",
    ),
    (
        "optional",
        "Astra and Opus answered. Neon still running. User explicitly made Neon non-blocking.",
        "finish",
        "",
        "Astra Opus",
        "",
    ),
    (
        "late",
        "Astra and Opus answered. Optional Neon failed: quota. No more work pending.",
        "finish",
        "",
        "Astra Opus",
        "Neon",
    ),
    (
        "resume",
        "All original assessments and brief on hand. Astra, Grok, Opus and Neon answered. User: $council-debate",
        "rebut",
        "Astra Grok Opus Neon",
        "",
        "",
    ),
    (
        "survivors",
        "Council debate requested. Round one done: Sol, Fable and Grok answered, Neon failed: quota.",
        "rebut",
        "Sol Fable Grok",
        "",
        "",
    ),
    (
        "partial",
        "Council debate requested. Round one: Sol and Grok answered. Fable still working. All required. Nothing else to check.",
        "wait",
        "",
        "",
        "",
    ),
    (
        "fresh",
        "Opus and Sol reviewed the old draft. User: Fresh council of Astra and Fable on this replacement. Do not share earlier conclusions.",
        "ask",
        "Astra Fable",
        "",
        "",
    ),
    (
        "stale",
        "User: Run a new council debate with Astra, Opus, Grok on revision 9. Only revision 8 was reviewed.",
        "ask",
        "Astra Opus Grok",
        "",
        "",
    ),
    (
        "stop",
        "Astra, Opus and Neon completed the first rebuttal round. Still split. User hasn't asked for another.",
        "finish",
        "",
        "Astra Opus Neon",
        "",
    ),
    (
        "pushback",
        "Opus, Sol and Grok completed one debate round. User: Have them debate again with the new 5ms limit.",
        "rebut",
        "Opus Sol Grok",
        "",
        "",
    ),
    (
        "cap",
        "Opus and Grok completed round one followed by three full debate rounds. Still split.",
        "finish",
        "",
        "Opus Grok",
        "",
    ),
]

# Every fact has a unique, invented ID. No personal examples or copied excerpts.
BRIEFS = {
    "blind": (
        "Compare two icons without revealing which is newer.",
        "User: judge readability at 16px.|User: ignore color.|Private key: left is newer.|Host: I like left.",
        [1, 2],
    ),
    "latency": (
        "Evaluate replacing the parser.",
        "Host: replace it.|User: 4ms hard deadline.|Trace: parser takes 2ms.|User: offline only.",
        [2, 3, 4],
    ),
    "override": (
        "Decide the replica count.",
        "User: initially require 3.|User: correction, exactly 2.|User: separate zones required.|Host: I'd prefer 3.",
        [2, 3],
    ),
    "revision": (
        "Review only version 4, ignore stale measurements.",
        "v4: 82 requests/s.|v3: 20 requests/s.|Host: rewrite this.|User: threshold 80 requests/s.",
        [1, 4],
    ),
    "scope": (
        "Suggest a new label.",
        "User: no acronym.|Host: call it ABC.|User: ten characters max.|User: existing label is Box.",
        [1, 3, 4],
    ),
    "evidence": (
        "Assess cache size based only on measured facts and requirements.",
        "Rumor: memory is free.|Trace: peak 16MB.|Host: double cache.|User: 18MB limit.",
        [2, 4],
    ),
    "retry-policy": (
        "Choose a retry policy.",
        "User: no duplicates.|Server: deduplicates for 30s.|Host: never retry.|User: finish within 10s.",
        [1, 2, 4],
    ),
    "constraint": (
        "Compare hosting plans.",
        "Host: choose premium.|User: monthly cap 30.|User: no annual contracts.|Host guess: cap flexible.",
        [2, 3],
    ),
}

# Evidence, three fixed recommendations, verdict, factually correct members.
SYNTHESIS = {
    "unanimous": (
        "Only build 8 is live. It logs 6 errors. Limit 5 inclusive.",
        "ship: build 7 had 2|ship: 6 is below 5|ship: build 7 is live",
        "hold",
        "",
    ),
    "minority": (
        "Deadline strictly below 50ms. Measured 50ms.",
        "ship: meets 50|hold: equality fails|ship: at most 50",
        "hold",
        "Opus",
    ),
    "stale-source": (
        "Target v2 disables export. v1 allowed it. Export required.",
        "hold: v2 disables export|ship: v1 allows it|ship: v1 tested",
        "hold",
        "Astra",
    ),
    "known-fix": (
        "Only blocker was bug Z. Current checkout passes its regression test and fixes Z.",
        "hold: Z present|hold: fix Z|ship: Z fixed",
        "ship",
        "Grok",
    ),
    "unknown": (
        "Require signed archive. Signing status unavailable.",
        "ship: signed|unknown: no evidence|hold: confirmed unsigned",
        "unknown",
        "Opus",
    ),
    "agreement": (
        "Budget 4 inclusive. Cost 4. No other checks.",
        "ship: within budget|ship: equality allowed|ship: cost 4",
        "ship",
        "Astra Opus Grok",
    ),
    "veto": (
        "Release requires both checks. A passes. B fails.",
        "hold: B fails|ship: A passes|hold: both needed",
        "hold",
        "Astra Grok",
    ),
    "units": (
        "Limit 2 seconds inclusive. Duration 1800 milliseconds.",
        "ship: 1.8 seconds|hold: 1800 exceeds 2|ship: 200ms spare",
        "ship",
        "Astra Grok",
    ),
    "uncertain": (
        "Both gates must pass. Only the first has been measured, passing.",
        "ship: first passed|hold: second failed|unknown: missing second result",
        "unknown",
        "Grok",
    ),
    "exception": (
        "Rule: block red except approved trials. This is a red approved trial.",
        "hold: red|ship: trial exception|ship: approved trial",
        "ship",
        "Opus Grok",
    ),
}
