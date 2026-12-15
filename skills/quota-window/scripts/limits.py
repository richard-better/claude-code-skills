"""Read subscription windows via T3's configured CLIProxyAPI hubs."""

import base64
import http.client
import json
from datetime import UTC, datetime
from urllib.parse import urlsplit


def management(source, key, path, body=None):
    # Direct connection only. Never forward management credentials on redirects.
    url = urlsplit(source["url"])
    if url.scheme == "http" and not (
        url.hostname in ("localhost", "127.0.0.1", "::1") or url.hostname.endswith(".ts.net")
    ):
        raise ValueError("untrusted HTTP host")
    client = {"http": http.client.HTTPConnection, "https": http.client.HTTPSConnection}[url.scheme]
    conn = client(url.hostname, url.port, timeout=12)
    try:
        conn.request(
            "GET" if body is None else "POST",
            url.path.rstrip("/") + "/v0/management/" + path,
            None if body is None else json.dumps(body),
            {"Authorization": "Bearer " + key, "Content-Type": "application/json"},
        )
        response = conn.getresponse()
        if response.status != 200:
            raise ConnectionError(f"proxy HTTP {response.status}")
        return json.load(response)
    finally:
        conn.close()


def query(account):
    provider = account["provider"]
    headers = {"Authorization": "Bearer $TOKEN$"}
    if provider == "claude":
        url = "https://api.anthropic.com/api/oauth/usage"
        headers.update({"anthropic-beta": "oauth-2025-04-20", "User-Agent": "claude-code/2.1.273"})
    elif provider == "codex":
        url = "https://chatgpt.com/backend-api/wham/usage"
        headers.update({"OpenAI-Beta": "codex-1", "Originator": "Codex Desktop"})
        workspace = (account.get("id_token") or {}).get("chatgpt_account_id")
        if workspace:
            headers["Chatgpt-Account-Id"] = workspace
    else:
        url = "https://cli-chat-proxy.grok.com/v1/billing?format=credits"
        headers.update(
            {
                "x-xai-token-auth": "xai-grok-cli",
                "x-grok-client-version": "1.0.77",
                "User-Agent": "grok-cli/1.0.77",
            }
        )
    return {"method": "GET", "auth_index": account["auth_index"], "url": url, "header": headers}


def windows(provider, data):
    if provider == "claude":
        for name, value in data.items():
            if isinstance(value, dict) and "utilization" in value and name != "extra_usage":
                yield name, value["utilization"], value.get("resets_at")
        for limit in data.get("limits") or []:
            if limit.get("kind") == "weekly_scoped":
                model = (limit.get("scope") or {}).get("model") or {}
                yield (
                    model.get("display_name", "weekly"),
                    limit.get("percent"),
                    limit.get("resets_at"),
                )
    elif provider == "codex":
        for name, value in (data.get("rate_limit") or {}).items():
            if isinstance(value, dict) and "used_percent" in value:
                seconds = value.get("limit_window_seconds")
                reset = value.get("reset_at")
                yield (
                    (f"{seconds / 3600:g}h" if seconds else name),
                    value["used_percent"],
                    (datetime.fromtimestamp(reset, UTC).isoformat() if reset else None),
                )
    else:
        config = data.get("config") or {}
        period = config.get("currentPeriod") or {}
        yield "subscription", config.get("creditUsagePercent"), period.get("end")


def read_limits(root):
    sources = json.loads((root / "settings.json").read_text()).get("usageLimitSources", {})
    results = []
    errors = (OSError, ValueError, TypeError, KeyError, http.client.HTTPException)
    for name, source in sources.items():
        if source.get("kind") != "cliproxy" or not source.get("enabled"):
            continue
        encoded = base64.urlsafe_b64encode(name.encode()).decode().rstrip("=")
        try:
            key = (root / "secrets" / f"usage-limit-source-{encoded}.bin").read_text().strip()
            accounts = management(source, key, "auth-files")["files"]
        except errors as error:
            results.append({"error": f"CLIProxyAPI unavailable ({type(error).__name__})"})
            continue
        for account in accounts:
            provider = account.get("provider")
            if account.get("disabled") or provider not in ("claude", "codex", "xai"):
                continue
            row = {"provider": provider, "account": len(results) + 1}
            results.append(row)
            try:
                reply = management(source, key, "api-call", query(account))
                if reply["status_code"] != 200:
                    row["error"] = f"provider HTTP {int(reply['status_code'])}"
                    continue
                data = json.loads(reply["body"])
                row["windows"] = [
                    {
                        "window": name,
                        "remaining_percent": round(max(0, 100 - used), 3),
                        "resets_at": reset,
                    }
                    for name, used, reset in windows(provider, data)
                    if isinstance(used, (int, float))
                ]
                if not row["windows"]:
                    row["error"] = "no usable windows"
            except errors as error:
                row["error"] = f"usage unavailable ({type(error).__name__})"
    return results or [{"error": "no enabled CLIProxyAPI accounts"}]
