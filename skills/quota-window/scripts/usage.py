"""Estimate local Claude and Codex transcript costs and read live CLIProxyAPI limits.

Time and session filters only affect costs. Named sessions and threads default to their full history. Estimates use T3's cached rates,
exclude deleted transcripts and may differ from invoices or custom T3 pricing.
"""

import argparse
import json
import math
import os
import re
import sqlite3
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path

from limits import read_limits


def timestamp(text):
    value = datetime.fromisoformat(text)
    if value.tzinfo is None:
        raise ValueError("include the UTC offset")
    return value.timestamp()


def iso(seconds):
    return datetime.fromtimestamp(seconds, UTC).isoformat(timespec="seconds")


def price(rate, usage, codex=False, tier=None):
    """Claude input excludes both caches. Codex input includes them."""
    read = usage.get("cached_input_tokens" if codex else "cache_read_input_tokens", 0)
    write = usage.get("cache_write_input_tokens" if codex else "cache_creation_input_tokens", 0)
    hour = min(write, (usage.get("cache_creation") or {}).get("ephemeral_1h_input_tokens", 0))
    fresh = usage["input_tokens"] - (read + write if codex else 0)
    output = usage["output_tokens"]  # includes reasoning
    if min(fresh, read, write, output) < 0:
        raise ValueError("invalid token counts")
    prompt = fresh + read + write
    if not rate:
        return prompt + output, None
    thresholds = [
        int(m[1])
        for key in rate
        if (m := re.fullmatch(r"input_cost_per_token_above_(\d+)k_tokens", key))
        and prompt > int(m[1]) * 1000
    ]
    context = f"_above_{max(thresholds)}k_tokens" if thresholds else ""
    speed = {"fast": "_priority", "priority": "_priority", "ultrafast": "_ultrafast"}.get(tier, "")
    multiplier = (
        (rate.get("provider_specific_entry") or {}).get("fast") if speed == "_priority" else None
    )
    if multiplier:
        speed = ""
    suffix = next(
        s for s in (context + speed, speed, context, "") if "input_cost_per_token" + s in rate
    )
    base = rate["input_cost_per_token"]
    inp = rate["input_cost_per_token" + suffix]
    out = rate.get("output_cost_per_token" + suffix, rate["output_cost_per_token"])

    def cache(key):
        return rate.get(key + suffix, rate.get(key, base) * inp / base if base else inp)

    creation = cache("cache_creation_input_token_cost")
    long_write = rate.get("cache_creation_input_token_cost_above_1hr", creation)
    usd = (
        fresh * inp
        + read * cache("cache_read_input_token_cost")
        + (write - hour) * creation
        + hour * long_write
        + output * out
    )
    return prompt + output, usd * (multiplier or 1)


def records(path, provider, warnings):
    session = model = tier = None
    ledger = False
    previous = None
    with path.open("rb") as stream:
        for index, line in enumerate(stream):
            try:
                event = json.loads(line)
                kind = event["type"]
                if provider == "claude":
                    if kind != "assistant":
                        continue
                    message = event["message"]
                    model = message.get("model")
                    usage = message.get("usage")
                    if not usage or not model or model == "<synthetic>":
                        continue
                    session = event["sessionId"]
                    key = (message.get("id"), event.get("requestId"))
                    yield (
                        (key if any(key) else (path, index)),
                        timestamp(event["timestamp"]),
                        session,
                        model,
                        usage,
                        usage.get("speed"),
                        event.get("costUSD"),
                    )
                    continue

                payload = event.get("payload") or {}
                if kind == "session_meta":
                    session = payload["id"]
                elif kind == "turn_context":
                    model = payload.get("model")
                    ledger = False
                elif payload.get("type") == "thread_settings_applied":
                    tier = (payload.get("thread_settings") or {}).get("service_tier")
                elif kind == "token_usage_record" and payload.get("response_id"):
                    ledger = True
                    yield (
                        payload["response_id"],
                        timestamp(event["timestamp"]),
                        session,
                        payload.get("model") or model,
                        payload["usage"],
                        tier,
                        None,
                    )
                elif payload.get("type") == "token_count" and payload.get("info"):
                    # Older Codex transcripts only have snapshots. Repeated totals are idle events.
                    info = payload["info"]
                    total = info.get("total_token_usage")
                    repeated = total is not None and total == previous
                    previous = total
                    if ledger or repeated or not info.get("last_token_usage"):
                        continue
                    yield (
                        (session, event["timestamp"]),
                        timestamp(event["timestamp"]),
                        session,
                        model,
                        info["last_token_usage"],
                        tier,
                        None,
                    )
            except (KeyError, ValueError, TypeError, AttributeError):
                warnings["malformed transcript lines"] += 1


def thread_sessions(root, thread):
    uri = (root / "statev2.sqlite").as_uri() + "?mode=ro"
    db = sqlite3.connect(uri, uri=True)
    try:
        rows = db.execute(
            """
            WITH RECURSIVE tree(id) AS (
              SELECT thread_id FROM orchestration_v2_projection_threads WHERE thread_id = ?
              UNION
              SELECT t.thread_id FROM orchestration_v2_projection_threads t JOIN tree
                ON json_extract(t.payload_json, '$.lineage.parentThreadId') = tree.id
            )
            SELECT DISTINCT json_extract(payload_json, '$.nativeThreadRef.nativeId')
            FROM orchestration_v2_projection_provider_threads WHERE thread_id IN tree
        """,
            (thread,),
        )
        return {row[0] for row in rows if row[0]}
    finally:
        db.close()


def costs(dirs, rates, start, end, sessions):
    warnings = Counter()
    unique = {}
    for provider, directory in dirs.items():
        if not directory.is_dir():
            warnings[f"missing {provider} transcripts"] += 1
            continue
        for path in directory.rglob("*.jsonl"):
            # Native logs end in their session UUID. Claude subagent files instead
            # use the parent UUID as a directory and an agent ID as the filename.
            if (
                sessions
                and path.stem[-36:] not in sessions
                and re.search(r"[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$", path.stem)
            ):
                continue
            try:
                if path.stat().st_mtime < start:
                    continue
                for key, at, session, model, usage, tier, reported in records(
                    path, provider, warnings
                ):
                    if not start <= at < end or (sessions and session not in sessions):
                        continue
                    try:
                        tokens, usd = price(rates.get(model), usage, provider == "codex", tier)
                    except (KeyError, ValueError, TypeError, StopIteration):
                        warnings["invalid usage or rate"] += 1
                        continue
                    if isinstance(reported, (int, float)):
                        usd = reported
                    # A streaming response can repeat across blocks with increasing output.
                    identity = provider, key
                    if identity not in unique or tokens > unique[identity][0]:
                        unique[identity] = tokens, usd, session, model
            except OSError:
                warnings["unreadable transcripts"] += 1

    groups = defaultdict(Counter)
    for (provider, _), (tokens, usd, session, model) in unique.items():
        group = groups[provider, session, model]
        group.update(requests=1, tokens=tokens, estimated_usd=usd or 0, unpriced=int(usd is None))
    found = {session for _, session, _ in groups}
    if sessions - found:
        warnings["sessions without matching usage"] = len(sessions - found)
    return {
        "priced_subtotal_usd": round(sum(g["estimated_usd"] for g in groups.values()), 6),
        "unpriced_requests": sum(g["unpriced"] for g in groups.values()),
        "warnings": warnings,
        "sessions": [
            {
                "provider": p,
                "session": s,
                "model": m,
                "requests": g["requests"],
                "tokens": g["tokens"],
                "estimated_usd": round(g["estimated_usd"], 6)
                if g["requests"] > g["unpriced"]
                else None,
                "unpriced": g["unpriced"],
            }
            for (p, s, m), g in sorted(groups.items(), key=lambda item: -item[1]["estimated_usd"])
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--limits-only", action="store_true")
    mode.add_argument("--cost-only", action="store_true", help="offline, no proxy requests")
    window = parser.add_mutually_exclusive_group()
    window.add_argument("--hours", type=float, help="lookback ending at --until (default 5 hours)")
    window.add_argument("--since", type=timestamp, help="inclusive ISO time with UTC offset")
    parser.add_argument(
        "--until", type=timestamp, help="exclusive ISO time with UTC offset (default now)"
    )
    parser.add_argument(
        "--session", action="append", default=[], help="native session ID, repeatable"
    )
    parser.add_argument(
        "--thread", action="append", default=[], help="T3 thread ID including children, repeatable"
    )
    args = parser.parse_args()
    if args.limits_only and (
        args.session
        or args.thread
        or any(x is not None for x in (args.hours, args.since, args.until))
    ):
        parser.error("time and session filters only apply to transcript costs")
    root = Path(os.getenv("T3CODE_HOME", Path.home() / ".t3")).resolve() / "userdata"
    now = datetime.now(UTC).timestamp()
    end = args.until if args.until is not None else now
    hours = args.hours if args.hours is not None else 5
    start = args.since if args.since is not None else end - hours * 3600
    if (args.thread or args.session) and args.hours is None and args.since is None:
        start = 0
    if not math.isfinite(start) or start >= end:
        parser.error("choose a positive time window")
    result = {}
    if not args.limits_only:
        sessions = set(args.session)
        for thread in args.thread:
            ids = thread_sessions(root, thread)
            if not ids:
                parser.error("no native sessions for T3 thread")
            sessions.update(ids)
        try:
            rates = json.loads((root / "usage-model-rates.json").read_text())
        except (OSError, ValueError):
            rates = {}
        as_of = rates.get("fetchedAtMs")
        dirs = {
            "claude": Path(os.getenv("CLAUDE_CONFIG_DIR", Path.home() / ".claude")) / "projects",
            "codex": Path(os.getenv("CODEX_HOME", Path.home() / ".codex")) / "sessions",
        }
        result["local_claude_codex"] = dict(
            since=iso(start) if start else "all available",
            until=iso(end),
            rates_as_of=iso(as_of / 1000) if as_of else None,
            **costs(dirs, rates.get("document", {}), start, end, sessions),
        )
    if not args.cost_only:
        result["checked_at"] = iso(datetime.now(UTC).timestamp())
        try:
            result["live_limits"] = read_limits(root)
        except (OSError, ValueError):
            result["live_limits"] = [{"error": "cannot read T3 settings"}]
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except sqlite3.Error:
        raise SystemExit("Cannot read T3 session bindings. Try --session with a native ID.")
