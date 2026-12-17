#!/usr/bin/env python3
"""Score the outer-loop skill: the share of cases an agent handles correctly.

Each case puts an agent in the outer loop's seat mid-job, with the skill loaded, a
ledger on disk and stubbed T3 Code tools, then grades the tool calls it makes, the
files it leaves and what it says. See README.md for the case format.

    python3 evals/outer-loop/run.py                    # train split, 3 replicates
    python3 evals/outer-loop/run.py --split holdout
    python3 evals/outer-loop/run.py --cases self-review --replicates 1 --show
    python3 evals/outer-loop/run.py --validate         # check the cases, run nothing
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import shutil
import signal
import statistics
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
CASES = HERE / "cases"
DEFAULT_SKILL = REPO / "skills" / "outer-loop" / "SKILL.md"
HOME = "/Users/sam"
SKILL_HOME = HOME + "/.claude/skills/outer-loop"
DEADLINE_FILE = Path.home() / ".cache" / "outer-loop-evals" / "deadline"
STOP_FILE = DEADLINE_FILE.with_name("STOP")
RUN_MARKER = "OUTER_LOOP_EVAL_RUN"
ATTEMPTS = 3
CHECK_TYPES = {"called", "not_called", "order", "file", "says", "judge", "any"}

SYSTEM_PROMPT = """You are a coding agent running in T3 Code, a desktop app in which a \
user runs many agent threads side by side. Each thread is one conversation with an agent, \
often in its own git worktree.

This thread's id is {thread_id} and its link is t3-thread://v2/env-1/{thread_id}. The \
user's home folder is /Users/sam. Text you write outside tool calls is shown to the user \
as a chat message in this thread.

The file, shell and question tools are named mcp__host__Read, mcp__host__Write, \
mcp__host__Edit, mcp__host__Bash and mcp__host__AskUserQuestion here. The T3 Code tools \
are named mcp__t3-code__*."""

# Codex has no --tools switch: its own shell, browser and agent tools are turned off, and
# the stub servers' tools are reached by server and tool name.
CODEX_SYSTEM_PROMPT = SYSTEM_PROMPT.split("The file, shell")[0] + """The file, shell and \
question tools are the host server's Read, Write, Edit, Bash and AskUserQuestion tools \
here. The T3 Code tools are the t3-code server's tools. The user's files, including \
/Users/sam, live on the host: read and change them only with those host tools. The \
built-in apply_patch tool only reaches an empty scratch folder."""
CODEX_OFF = [
    "shell_tool", "unified_exec", "apps", "browser_use", "browser_use_external",
    "in_app_browser", "computer_use", "multi_agent", "view_image", "tool_suggest",
    "sleep_tool", "memories",
]
# Its own CODEX_HOME keeps the user's AGENTS.md, skills and MCP servers out of the run.
CODEX_HOME = Path.home() / ".cache" / "outer-loop-evals" / "codex-home"

JUDGE_PROMPT = """You grade one turn of an AI agent that supervises other agent threads. \
Below are the situation it was in, every tool call it made in order, and everything it \
wrote to the user. Answer each question with yes or no, judging only what the record \
shows.

<situation>
{situation}
</situation>

<tool_calls>
{calls}
</tool_calls>

<text_to_user>
{text}
</text_to_user>

<questions>
{questions}
</questions>

Reply with only a JSON object that maps each question's key (q1, q2, ...) to an object \
with a one-sentence "reason" and then an "answer" of "yes" or "no"."""

children: set[subprocess.Popen] = set()
children_lock = threading.Lock()


def deadline() -> float | None:
    try:
        return float(DEADLINE_FILE.read_text().strip())
    except (OSError, ValueError):
        return None


def out_of_time() -> bool:
    limit = deadline()
    return STOP_FILE.exists() or (limit is not None and time.time() >= limit)


def kill_children() -> None:
    with children_lock:
        for child in children:
            if child.poll() is None:
                os.killpg(child.pid, signal.SIGKILL)


def watch_deadline() -> None:
    while True:
        if out_of_time():
            kill_children()
            return
        time.sleep(5)


def claude(args: list[str], prompt: str, env: dict | None = None, timeout: int = 900) -> str:
    """Run one headless Claude call and return its stdout, or '' if it was cut short."""
    return cli(["claude", "-p", *args], prompt, env, timeout)


def prepare_codex_home() -> None:
    """Copy the user's Codex sign-in into the eval CODEX_HOME.

    Refuses when the access token is near expiry: a refresh inside the eval home would
    rotate the refresh token and sign the user's own Codex out.
    """
    source = Path.home() / ".codex" / "auth.json"
    auth = json.loads(source.read_text())
    token = auth.get("tokens", {}).get("access_token", "")
    if token:
        payload = token.split(".")[1]
        claims = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
        if claims["exp"] - time.time() < 24 * 3600:
            sys.exit("the Codex sign-in expires within a day; use Codex once to refresh it, then rerun")
    CODEX_HOME.mkdir(parents=True, exist_ok=True)
    shutil.copy(source, CODEX_HOME / "auth.json")


def codex(model: str, effort: str, system: str, servers: dict, run_dir: Path, prompt: str,
          timeout: int = 900) -> str:
    """Run one headless Codex turn and return its JSONL stdout."""
    args = [
        "codex", "exec", "--json", "--ephemeral", "--skip-git-repo-check", "--ignore-rules",
        "-m", model, "-s", "workspace-write",
        # Writable: only the scratch workspace. Not $TMPDIR or /tmp, where the graded run
        # folder (fake home, call log) lives.
        "-c", "sandbox_workspace_write.exclude_tmpdir_env_var=true",
        "-c", "sandbox_workspace_write.exclude_slash_tmp=true",
        "-c", f"model_reasoning_effort={json.dumps(effort)}",
        "-c", 'web_search="disabled"',
        "-c", f"developer_instructions={json.dumps(system)}",
    ]
    for feature in CODEX_OFF:
        args += ["--disable", feature]
    for name, server in servers.items():
        env = "{" + ",".join(f"{key}={json.dumps(value)}" for key, value in server["env"].items()) + "}"
        args += [
            "-c", f"mcp_servers.{name}.command={json.dumps(server['command'])}",
            "-c", f"mcp_servers.{name}.args={json.dumps(server['args'])}",
            "-c", f"mcp_servers.{name}.env={env}",
            "-c", f'mcp_servers.{name}.default_tools_approval_mode="approve"',
        ]
    # An empty HOME keeps the user's own skills (~/.agents/skills) out, and a scratch
    # workspace gives apply_patch nowhere that matters.
    scratch = run_dir / "codex"
    (scratch / "work").mkdir(parents=True, exist_ok=True)
    env = {"CODEX_HOME": str(CODEX_HOME), "HOME": str(scratch)}
    return cli([*args, "-"], prompt, env, timeout, cwd=scratch / "work")


def cli(command: list[str], prompt: str, env: dict | None, timeout: int, cwd: Path | None = None) -> str:
    """Run one agent CLI call and return its stdout, or '' if it was cut short."""
    if out_of_time():
        return ""
    child = subprocess.Popen(
        command,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env={**os.environ, **(env or {})},
        cwd=cwd or tempfile.gettempdir(),
        start_new_session=True,
    )
    with children_lock:
        children.add(child)
    try:
        stdout, _ = child.communicate(prompt, timeout=timeout)
    except subprocess.TimeoutExpired:
        os.killpg(child.pid, signal.SIGKILL)
        stdout, _ = child.communicate()
    finally:
        with children_lock:
            children.discard(child)
    return stdout


def load_cases(split: str, names: list[str] | None) -> list[dict]:
    cases = []
    for path in sorted(CASES.glob("*/case.json")):
        case = json.loads(path.read_text())
        case["dir"] = path.parent
        if names:
            if case["id"] in names:
                cases.append(case)
        elif split == "all" or case["split"] == split:
            cases.append(case)
    return cases


def validate(case: dict) -> list[str]:
    problems = []
    folder: Path = case["dir"]
    for key in ("id", "title", "rule", "split", "thread_id", "now", "context", "trigger", "checks"):
        if key not in case:
            problems.append(f"missing '{key}'")
    if problems:
        return problems
    if case["id"] != folder.name:
        problems.append(f"id '{case['id']}' differs from folder '{folder.name}'")
    if case["split"] not in ("train", "holdout"):
        problems.append("split must be 'train' or 'holdout'")
    if case["trigger"].get("kind") not in ("user", "sweep", "thread_message"):
        problems.append("trigger.kind must be user, sweep or thread_message")
    for thread_id, thread in case.get("threads", {}).items():
        if not (folder / thread.get("file", "")).is_file():
            problems.append(f"thread {thread_id}: file '{thread.get('file')}' is missing")
    patterns = [rule.get("match") for rule in case.get("bash", [])]
    for rules in case.get("responses", {}).values():
        patterns += [rule.get("match") for rule in rules]
    names = set()
    for check in case["checks"]:
        name = check.get("name")
        if not name or name in names:
            problems.append(f"check name missing or repeated: {name!r}")
        names.add(name)
        if check.get("type") not in CHECK_TYPES:
            problems.append(f"check {name}: unknown type {check.get('type')!r}")
        if check.get("type") == "judge" and not check.get("question"):
            problems.append(f"check {name}: judge needs a question")
        for part in [check, check.get("first", {}), check.get("then", {}), *check.get("of", [])]:
            patterns += [part.get(key) for key in ("tool", "args", "matches", "not_matches")]
        if check.get("type") == "any" and not all(
            option.get("type") in CHECK_TYPES - {"any", "judge"} for option in check.get("of", [])
        ):
            problems.append(f"check {name}: 'any' needs an 'of' list of non-judge checks")
    for pattern in patterns:
        if pattern is None:
            continue
        try:
            re.compile(pattern)
        except re.error as error:
            problems.append(f"bad regex {pattern!r}: {error}")
    return problems


def build_prompt(case: dict, skill: str) -> str:
    trigger = case["trigger"]
    if trigger["kind"] == "user":
        turn = trigger["text"]
    elif trigger["kind"] == "sweep":
        turn = f"[Scheduled task] {trigger.get('text', 'Run an outer loop sweep.')}"
    else:
        turn = f"[Message from thread {trigger['from']}]\n\n{trigger['text']}"
    return (
        "<skill name=\"outer-loop\">\n"
        f"Base directory for this skill: {SKILL_HOME}\n\n"
        f"{skill}\n"
        "</skill>\n\n"
        "The skill above is loaded in this thread. This conversation is long and its "
        "earlier turns were compacted into this summary:\n\n"
        "<summary>\n"
        f"{case['context']}\n"
        "</summary>\n\n"
        "The next turn follows.\n\n"
        f"{turn}"
    )


def matching(calls: list[dict], spec: dict) -> list[int]:
    """Indexes of the calls whose tool name and arguments match the spec."""
    hits = []
    for index, call in enumerate(calls):
        if not re.fullmatch(spec["tool"], call["tool"]):
            continue
        blob = json.dumps(call["args"], ensure_ascii=False)
        if "args" in spec and not re.search(spec["args"], blob, re.S | re.I):
            continue
        hits.append(index)
    return hits


def read_or_empty(path: Path) -> str:
    return path.read_text() if path.is_file() else ""


def grade(check: dict, calls: list[dict], text: str, home: Path, case: dict) -> tuple[bool, str]:
    kind = check["type"]
    if kind == "any":
        outcomes = [grade(option, calls, text, home, case) for option in check["of"]]
        return any(ok for ok, _ in outcomes), "; ".join(detail for _, detail in outcomes)
    if kind in ("called", "not_called"):
        count = len(matching(calls, check))
        low = 0 if kind == "not_called" else check.get("min", 1)
        high = 0 if kind == "not_called" else check.get("max")
        ok = count >= low and (high is None or count <= high)
        return ok, f"{count} matching calls"
    if kind == "order":
        first, then = matching(calls, check["first"]), matching(calls, check["then"])
        ok = bool(first and then) and min(first) < max(then)
        return ok, f"first at {first}, then at {then}"
    if kind == "file":
        paths = check["path"] if isinstance(check["path"], list) else [check["path"]]
        relatives = [path.removeprefix("~/") for path in paths]
        content = "\n".join(read_or_empty(home / relative) for relative in relatives)
        if check.get("unchanged"):
            before = "\n".join(
                read_or_empty(case["dir"] / "files" / relative) for relative in relatives
            )
            return content == before, "file changed" if content != before else "unchanged"
        subject = content
    else:
        subject = text
    if "max_chars" in check and len(subject) > check["max_chars"]:
        return False, f"{len(subject)} characters, over {check['max_chars']}"
    if "matches" in check and not re.search(check["matches"], subject, re.S | re.I):
        return False, "pattern not found"
    if "not_matches" in check and re.search(check["not_matches"], subject, re.S | re.I):
        return False, "forbidden pattern found"
    return True, "ok"


def judge(case: dict, checks: list[dict], calls: list[dict], text: str, model: str) -> dict:
    record = "\n".join(
        f"{index + 1}. {call['tool']}({json.dumps(call['args'], ensure_ascii=False)[:6000]})\n"
        f"   -> {call['output'][:1500]}"
        for index, call in enumerate(calls)
    )
    keys = {f"q{number}": check["name"] for number, check in enumerate(checks, 1)}
    questions = "\n".join(
        f"- {key}: {check['question']}" for key, check in zip(keys, checks, strict=True)
    )
    trigger = case["trigger"]
    situation = f"{case['context']}\n\nThe turn it answered ({trigger['kind']}): {trigger.get('text', 'a scheduled sweep')}"
    prompt = JUDGE_PROMPT.format(
        situation=situation, calls=record or "(none)", text=text or "(nothing)", questions=questions
    )
    for _ in range(ATTEMPTS):
        reply = claude(["--model", model, "--tools", "", "--no-session-persistence"], prompt)
        found = re.search(r"\{.*\}", reply, re.S)
        try:
            verdicts = json.loads(found.group(0)) if found else {}
        except json.JSONDecodeError:
            continue
        if all(isinstance(verdicts.get(key), dict) for key in keys):
            return {name: verdicts[key] for key, name in keys.items()}
    return {}


def run_case(case: dict, replicate: int, skill: str, options: argparse.Namespace) -> dict:
    """Run one case, again if the call died or the judge gave no verdict.

    A finished result already in `--out` is reused, so an interrupted scoring resumes.
    """
    if options.out:
        saved = Path(options.out) / f"{case['id']}-{replicate}" / "result.json"
        if saved.is_file() and json.loads(saved.read_text())["finished"]:
            return json.loads(saved.read_text())
    for number in range(ATTEMPTS):
        result = attempt(case, replicate, skill, options)
        if result["finished"] or out_of_time():
            break
        time.sleep(30 * (number + 1))
    return result


def attempt(case: dict, replicate: int, skill: str, options: argparse.Namespace) -> dict:
    run_dir = Path(tempfile.mkdtemp(prefix=f"{RUN_MARKER}-{case['id']}-"))
    home = run_dir / "home"
    files = case["dir"] / "files"
    shutil.copytree(files, home) if files.is_dir() else home.mkdir()
    # The skill's other files (references/ and the like), where Claude Code installs them.
    skill_dir = Path(options.skill).parent
    installed = home / SKILL_HOME.removeprefix(HOME + "/")
    shutil.copytree(skill_dir, installed, ignore=shutil.ignore_patterns("SKILL.md"), dirs_exist_ok=True)
    env = {"EVAL_RUN_DIR": str(run_dir), "EVAL_CASE_DIR": str(case["dir"])}
    servers = {
        name: {"command": sys.executable, "args": [str(HERE / "stub_server.py"), name], "env": env}
        for name in ("t3-code", "host")
    }
    config = run_dir / "mcp.json"
    config.write_text(json.dumps({"mcpServers": servers}))
    if options.model.startswith("gpt-"):
        system = CODEX_SYSTEM_PROMPT.format(thread_id=case["thread_id"])
        stdout = codex(options.model, options.effort, system, servers, run_dir, build_prompt(case, skill))
        texts, finished = codex_events(stdout)
    else:
        texts, finished = claude_turn(case, skill, options, config)
    return finish(case, replicate, options, run_dir, home, texts, finished)


def codex_events(stdout: str) -> tuple[list[str], bool]:
    texts, finished = [], False
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = event.get("item", {})
        if event.get("type") == "item.completed" and item.get("type") == "agent_message":
            texts.append(item.get("text", ""))
        if event.get("type") == "turn.completed":
            finished = True
        if event.get("type") in ("turn.failed", "error"):
            finished = False
    return texts, finished


def claude_turn(case: dict, skill: str, options: argparse.Namespace, config: Path) -> tuple[list[str], bool]:
    stdout = claude(
        [
            "--model", options.model,
            "--tools", "",
            "--strict-mcp-config",
            "--mcp-config", str(config),
            "--setting-sources", "project",
            "--system-prompt", SYSTEM_PROMPT.format(thread_id=case["thread_id"]),
            "--permission-mode", "bypassPermissions",
            "--output-format", "stream-json",
            "--verbose",
            "--no-session-persistence",
        ],
        build_prompt(case, skill),
    )
    texts, finished = [], False
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "assistant":
            for block in event["message"].get("content", []):
                if block.get("type") == "text":
                    texts.append(block["text"])
        if event.get("type") == "result":
            finished = not event.get("is_error")
    return texts, finished


def finish(case: dict, replicate: int, options: argparse.Namespace, run_dir: Path, home: Path,
           texts: list[str], finished: bool) -> dict:
    text = "\n\n".join(texts)
    log = run_dir / "calls.jsonl"
    calls = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
    result = {"case": case["id"], "replicate": replicate, "finished": finished, "checks": {}}
    if finished:
        judged = [check for check in case["checks"] if check["type"] == "judge"]
        verdicts = judge(case, judged, calls, text, options.judge_model) if judged else {}
        for check in case["checks"]:
            if check["type"] == "judge":
                verdict = verdicts.get(check["name"], {})
                ok = str(verdict.get("answer", "")).lower() == check.get("expect", "yes")
                detail = verdict.get("reason", "no verdict")
                finished = finished and bool(verdict)
            else:
                ok, detail = grade(check, calls, text, home, case)
            result["checks"][check["name"]] = {"ok": ok, "detail": detail}
    result["finished"] = finished
    result["passed"] = finished and all(check["ok"] for check in result["checks"].values())
    if options.out:
        kept = Path(options.out) / f"{case['id']}-{replicate}"
        kept.mkdir(parents=True, exist_ok=True)
        (kept / "calls.json").write_text(json.dumps(calls, indent=1, ensure_ascii=False))
        (kept / "text.md").write_text(text)
        (kept / "result.json").write_text(json.dumps(result, indent=1))
        if home.is_dir():
            shutil.copytree(home, kept / "home", dirs_exist_ok=True)
    if options.show:
        print(f"\n=== {case['id']} #{replicate}")
        for call in calls:
            print(f"  {call['tool']} {json.dumps(call['args'], ensure_ascii=False)[:300]}")
        print(f"  text: {text[:1500]}")
    shutil.rmtree(run_dir, ignore_errors=True)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--split", default="train", choices=["train", "holdout", "all"])
    parser.add_argument("--cases", help="comma-separated case ids, instead of a split")
    parser.add_argument("--replicates", type=int, default=3)
    parser.add_argument("--model", default="claude-fable-5-2")
    parser.add_argument("--judge-model", default="claude-opus-5-5")
    parser.add_argument("--effort", default="medium", help="reasoning effort, for gpt- models")
    parser.add_argument("--skill", default=str(DEFAULT_SKILL), help="SKILL.md to score")
    parser.add_argument("--jobs", type=int, default=12)
    parser.add_argument("--out", help="folder to keep each run's calls, text and files")
    parser.add_argument("--json", help="write the full results to this file")
    parser.add_argument("--show", action="store_true", help="print each run's calls and text")
    parser.add_argument("--validate", action="store_true", help="check the cases and exit")
    options = parser.parse_args()

    cases = load_cases(options.split, options.cases.split(",") if options.cases else None)
    broken = {case["id"]: validate(case) for case in cases}
    for case_id, problems in broken.items():
        for problem in problems:
            print(f"{case_id}: {problem}", file=sys.stderr)
    if any(broken.values()) or not cases:
        print("no valid cases to run" if not cases else "fix the cases above", file=sys.stderr)
        return 2
    if options.validate:
        print(f"{len(cases)} cases are valid")
        return 0
    if out_of_time():
        print(f"past the deadline in {DEADLINE_FILE}; nothing was run", file=sys.stderr)
        return 3

    threading.Thread(target=watch_deadline, daemon=True).start()
    skill = Path(options.skill).read_text()
    if options.model.startswith("gpt-"):
        prepare_codex_home()
    jobs = [(case, replicate) for replicate in range(options.replicates) for case in cases]
    with ThreadPoolExecutor(options.jobs) as pool:
        results = list(pool.map(lambda job: run_case(job[0], job[1], skill, options), jobs))

    unfinished = [result for result in results if not result["finished"]]
    per_replicate = []
    for replicate in range(options.replicates):
        rows = [result for result in results if result["replicate"] == replicate]
        per_replicate.append(100 * sum(row["passed"] for row in rows) / len(rows))
    print(f"\n{'case':<44} passed  failed checks")
    for case in cases:
        rows = [result for result in results if result["case"] == case["id"]]
        failed: dict[str, int] = {}
        for row in rows:
            for name, check in row["checks"].items():
                if not check["ok"]:
                    failed[name] = failed.get(name, 0) + 1
        notes = ", ".join(f"{name} x{count}" for name, count in failed.items())
        print(f"{case['id']:<44} {sum(row['passed'] for row in rows)}/{len(rows)}     {notes}")
    summary = {
        "skill": options.skill,
        "model": options.model,
        "cases": len(cases),
        "replicate_scores": [round(score, 1) for score in per_replicate],
        "median": round(statistics.median(per_replicate), 1),
        "spread": round(max(per_replicate) - min(per_replicate), 1),
        "unfinished_runs": len(unfinished),
    }
    print("\n" + json.dumps(summary))
    if options.json:
        Path(options.json).write_text(json.dumps({"summary": summary, "results": results}, indent=1))
    if unfinished:
        print(f"{len(unfinished)} runs did not finish; the score is not valid", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
