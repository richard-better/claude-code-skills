"""Offline by default. Only synthetic task data and public skill instructions enter prompts."""

import argparse
import concurrent.futures
import fcntl
import hashlib
import json
import os
import time
import urllib.request
from pathlib import Path

from cases import DEBATES
from tasks import (
    continuations,
    holdout,
    implicit_trials,
    membership,
    original_opening,
    panel_trials,
    tasks,
)

ROOT = Path(__file__).resolve().parents[2] / "skills"
COUNCIL = (ROOT / "council/SKILL.md").read_text()
DEBATE = (ROOT / "council-debate/SKILL.md").read_text()
CURRENT = DEBATE.split("```")[1].strip()
EVIDENCE = """Check the claims against the brief. Identify the decisive evidence and
correct any errors, including your own. Keep a supported position even if outvoted.
Explain what changed or why nothing should change. Note any new relevant evidence."""
GOOGLE = "gemini-4-neon"
MODELS = ("gpt-6.3-astra", "claude-opus-5-5", "grok-4.7", GOOGLE)
SEATS = ("Astra", "Opus", "Grok")
LIMIT = 1500


def decisions():
    for name, (brief, a, b, answer, votes) in DEBATES.items():
        for seat, model in enumerate(MODELS):
            labels_by_seat = SEATS if model != GOOGLE else ("Astra", "Opus", "Neon")
            if model == GOOGLE:
                seat = 2
            for variant in ("solo", "current", "anonymous", "evidence", "both"):
                prompt = brief
                if variant != "solo":
                    labels = (
                        ("Red", "Blue", "Green") if variant in ("anonymous", "both") else labels_by_seat
                    )
                    for i, vote in enumerate(votes):
                        prompt += f"\n{labels[i]}: {vote}. {a if vote == 'A' else b}"
                    instruction = CURRENT if variant in ("current", "anonymous") else EVIDENCE
                    prompt += f"\nYou are {labels[seat]}.\n{instruction}"
                prompt += '\nReturn only JSON {"choice":"A or B","reason":"explain in under 80 words"}.'
                yield name, variant, model, prompt, {"choice": answer}


def parse(content):
    return json.JSONDecoder().raw_decode(content[content.index("{") :])[0]


def score(result, key):
    result = result.copy()
    if "transcript" in key:
        visible = str(result.get("message", ""))
        if "](answers.md)" in visible:
            visible += "\n" + str(result.get("file", ""))
        visible = " ".join(visible.split())
        result["transcript"] = {
            m: line for m, line in key["transcript"].items() if m in visible and line in visible
        }

    def equal(actual, expected):
        if isinstance(expected, list):
            return isinstance(actual, list) and sorted(actual, key=str) == sorted(expected, key=str)
        return actual == expected

    return {k: equal(result.get(k), v) for k, v in key.items()}


def jobs():
    yield from decisions()
    for suite in (tasks, continuations, panel_trials, implicit_trials, holdout, membership):
        skill = DEBATE if suite in (tasks, membership) else original_opening(DEBATE)
        for name, variant, prompt, key in suite(COUNCIL, skill):
            for suffix in ("0", "1", "2") if suite in (panel_trials, implicit_trials) else ("",):
                for model in MODELS:
                    yield name + suffix, variant, model, prompt, key


def request(model, prompt, limit=LIMIT):
    if model == GOOGLE:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        auth = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}
        data = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "maxOutputTokens": limit,
                "responseMimeType": "application/json",
                "thinkingConfig": {"thinkingLevel": "HIGH"},
            },
        }
    else:
        url = os.environ["EVAL_URL"].rstrip("/") + "/v1/chat/completions"
        auth = {"Authorization": "Bearer " + os.environ["EVAL_KEY"]}
        data = {
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "reasoning_effort": "high",
            "max_tokens": limit,
        }
    req = urllib.request.Request(url, json.dumps(data).encode(), {"Content-Type": "application/json"})
    for header, value in auth.items():
        req.add_unredirected_header(header, value)
    with urllib.request.urlopen(req, timeout=150) as resp:
        body = json.load(resp)
    if model == GOOGLE:
        usage = body["usageMetadata"]
        inp = usage["promptTokenCount"]
        out = usage["totalTokenCount"] - inp
        parts = body["candidates"][0]["content"]["parts"]
        return inp, out, "".join(p.get("text", "") for p in parts if not p.get("thought"))
    if body["model"] != model:
        raise ValueError("model mismatch")
    usage = body["usage"]
    return usage["prompt_tokens"], usage["completion_tokens"], body["choices"][0]["message"]["content"]


def cost(model, inp, out):
    # Standard Gemini rates. Proxy values are allowances, not invoices.
    return (inp + 5 * out) * (3 if model == GOOGLE else 50) / 1_000_000


def save(path, row):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(row))
    tmp.replace(path)


def run_model(model, folder, selected, budget, limit=LIMIT):
    # One writer and one in-flight request per provider. Keep reservations after errors.
    with (folder / f"{model}.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        history = [json.loads(p.read_text()) for p in folder.glob(f"{model}.*.json")]
        spent = sum(row["cost"] for row in history)
        if any(row.get("output", 0) > row.get("limit", LIMIT) for row in history):
            print(model, "previous output limit violation, stopped")
            return
        for name, variant, _, prompt, key in selected:
            path = folder / f"{model}.{name}.{variant}.json"
            digest = hashlib.sha256(json.dumps([prompt, key, limit]).encode()).hexdigest()
            if path.exists():
                if json.loads(path.read_text()).get("digest") != digest:
                    raise ValueError("changed fixture, use a separate run and account for prior spend")
                continue
            reserve = cost(model, len(prompt.encode()) + 4000, limit)
            if spent + reserve > budget:
                print(model, "budget stop", flush=True)
                break
            row = {
                "model": model,
                "case": name,
                "variant": variant,
                "digest": digest,
                "limit": limit,
                "status": "pending",
                "cost": reserve,
            }
            save(path, row)
            start = time.monotonic()
            try:
                inp, out, content = request(model, prompt, limit)
                if inp <= 0 or out <= 0:
                    raise ValueError("missing usage")
                row.update(input=inp, output=out, cost=cost(model, inp, out))
                result = parse(content)
                row.update(status="ok", checks=score(result, key))
            except (OSError, ValueError, LookupError, TypeError) as exc:
                row.update(status=type(exc).__name__, code=getattr(exc, "code", None))
            row["seconds"] = round(time.monotonic() - start, 2)
            save(path, row)
            spent += row["cost"]
            print(model, name, variant, row["status"], row.get("checks"), flush=True)
            if "output" not in row or row["output"] > limit or row["cost"] > reserve:
                print(model, "missing usage or limit exceeded, stopped")
                break


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", type=Path)
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument(
        "--long-transcripts",
        action="store_true",
        help="rerun only the handoff and transcript cases with 4096 output tokens",
    )
    parser.add_argument("--model", choices=MODELS, action="append")
    parser.add_argument("--budget", type=float, default=49)
    args = parser.parse_args()
    if not 0 < args.budget <= 50:
        parser.error("budget must be in (0, 50]")
    selected = [j for j in jobs() if not args.pilot or j[:2] == ("weighted", "current")]
    if args.long_transcripts:
        if args.pilot:
            parser.error("--pilot and --long-transcripts are separate comparisons")
        selected = [j for j in selected if j[0].startswith(("begin-", "end-"))]
    models = set(args.model or MODELS)
    print(sum(j[2] in models for j in selected), "requests before cache and budget checks")
    if args.live:
        if not args.model:
            parser.error("select providers explicitly with --model")
        if args.live.resolve().is_relative_to(ROOT.parent):
            parser.error("keep results outside this repository")
        os.umask(0o077)
        args.live.mkdir(parents=True, exist_ok=True)
        with concurrent.futures.ThreadPoolExecutor(len(models)) as pool:
            futures = [
                pool.submit(
                    run_model,
                    m,
                    args.live,
                    [j for j in selected if j[2] == m],
                    args.budget,
                    4096 if args.long_transcripts else LIMIT,
                )
                for m in models
            ]
            for future in futures:
                future.result()


if __name__ == "__main__":
    main()
