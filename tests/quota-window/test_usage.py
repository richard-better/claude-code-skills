import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skills/quota-window/scripts"))
import limits
import usage

sys.path.pop(0)

RATE = {
    "input_cost_per_token": 1,
    "output_cost_per_token": 3,
    "cache_read_input_token_cost": 0.1,
    "cache_creation_input_token_cost": 2,
    "cache_creation_input_token_cost_above_1hr": 4,
}


def test_pricing():
    claude = {
        "input_tokens": 10,
        "output_tokens": 5,
        "cache_creation_input_tokens": 4,
        "cache_creation": {"ephemeral_1h_input_tokens": 2},
        "cache_read_input_tokens": 20,
    }
    codex = {
        "input_tokens": 34,
        "cached_input_tokens": 20,
        "cache_write_input_tokens": 4,
        "output_tokens": 5,
        "reasoning_output_tokens": 3,
    }
    assert usage.price(RATE, claude) == (39, 39)
    assert usage.price(RATE, codex, True) == (39, 35)
    fast = dict(RATE, provider_specific_entry={"fast": 2})
    assert usage.price(fast, claude, tier="fast") == (39, 78)
    large = dict(
        RATE, input_cost_per_token_above_1k_tokens=2, output_cost_per_token_above_1k_tokens=5
    )
    assert usage.price(large, {"input_tokens": 1001, "output_tokens": 1}) == (1002, 2007)


def test_window_session_and_streaming(tmp_path):
    def block(second, output, session="a"):
        return {
            "timestamp": f"2026-01-01T00:00:0{second}Z",
            "type": "assistant",
            "sessionId": session,
            "message": {
                "id": str(second),
                "model": "m",
                "usage": {"input_tokens": 1, "output_tokens": output},
            },
        }

    events = [block(0, 1), block(1, 1), block(1, 2), block(2, 3, "b"), block(3, 5)]
    (tmp_path / "log.jsonl").write_text("\n".join(map(json.dumps, events)))
    start = usage.timestamp("2026-01-01T01:00:01+01:00")
    report = usage.costs({"claude": tmp_path}, {"m": RATE}, start, start + 2, {"a"})
    assert report["priced_subtotal_usd"] == 7
    assert report["sessions"][0]["requests"] == 1
    unpriced = usage.costs({"claude": tmp_path}, {}, start, start + 2, set())
    assert unpriced["unpriced_requests"] == 2
    assert unpriced["sessions"][0]["estimated_usd"] is None


def test_codex_ledger_and_snapshots(tmp_path):
    tokens = {"input_tokens": 20, "output_tokens": 2}
    snap = {
        "type": "token_count",
        "info": {"last_token_usage": tokens, "total_token_usage": tokens},
    }
    events = [
        ("session_meta", {"id": "a"}),
        ("turn_context", {"model": "m"}),
        ("event_msg", snap),
        ("event_msg", snap),
        ("turn_context", {"model": "m"}),
        ("token_usage_record", {"response_id": "r", "usage": tokens}),
        ("event_msg", snap),
    ]
    (tmp_path / "log.jsonl").write_text(
        "\n".join(
            json.dumps({"type": k, "payload": p, "timestamp": f"2026-01-01T00:00:0{i}Z"})
            for i, (k, p) in enumerate(events)
        )
    )
    report = usage.costs({"codex": tmp_path}, {"m": RATE}, 0, 2e9, set())
    assert report["sessions"][0]["requests"] == 2
    assert report["priced_subtotal_usd"] == 52


def test_thread_includes_descendants_and_handoffs(tmp_path):
    with sqlite3.connect(tmp_path / "statev2.sqlite") as db:
        db.executescript("""
        CREATE TABLE orchestration_v2_projection_threads(thread_id, payload_json);
        CREATE TABLE orchestration_v2_projection_provider_threads(thread_id, payload_json);
        INSERT INTO orchestration_v2_projection_threads VALUES
          ('a','{}'), ('b','{"lineage":{"parentThreadId":"a"}}'), ('c','{}');
        INSERT INTO orchestration_v2_projection_provider_threads VALUES
          ('a','{"nativeThreadRef":{"nativeId":"one"}}'), ('a','{"nativeThreadRef":{"nativeId":"two"}}'),
          ('b','{"nativeThreadRef":{"nativeId":"three"}}'), ('c','{"nativeThreadRef":{"nativeId":"other"}}');
        """)
    assert usage.thread_sessions(tmp_path, "a") == {"one", "two", "three"}


def test_proxy_keeps_credentials_private_and_isolates_failures(tmp_path, monkeypatch):
    (tmp_path / "settings.json").write_text(
        json.dumps({"usageLimitSources": {"hub": {"kind": "cliproxy", "enabled": True}}})
    )
    (tmp_path / "secrets").mkdir()
    (tmp_path / "secrets/usage-limit-source-aHVi.bin").write_text("private")

    def proxy(source, key, path, body=None):
        assert key == "private"
        if path == "auth-files":
            return {"files": [{"provider": p, "auth_index": p} for p in ("codex", "claude")]}
        assert body["method"] == "GET"
        if body["auth_index"] == "codex":
            return {"status_code": 429, "body": "private"}
        return {"status_code": 200, "body": '{"five_hour":{"utilization":34}}'}

    monkeypatch.setattr(limits, "management", proxy)
    result = limits.read_limits(tmp_path)
    assert "private" not in json.dumps(result)
    assert result[0]["error"] == "provider HTTP 429"
    assert result[1]["windows"][0]["remaining_percent"] == 66
