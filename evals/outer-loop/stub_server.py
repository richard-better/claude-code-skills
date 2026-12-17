#!/usr/bin/env python3
"""Stub MCP server for the outer-loop evals.

Serves two tool sets over stdio, picked by the first argument:

- `t3-code`: the T3 Code thread and schedule tools the skill drives.
- `host`: Read, Write, Edit, Bash and AskUserQuestion, backed by a throwaway
  home folder and canned command output, so a run never touches the real machine.

Every call is appended to the run's `calls.jsonl`. Answers come from the case's
`responses` and `bash` rules, with plain defaults for everything else.
"""

from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HOME = "/Users/sam"

SERVER = sys.argv[1]
RUN_DIR = Path(os.environ["EVAL_RUN_DIR"])
CASE_DIR = Path(os.environ["EVAL_CASE_DIR"])
CASE = json.loads((CASE_DIR / "case.json").read_text())
VFS = RUN_DIR / "home"
LOG = RUN_DIR / "calls.jsonl"
COUNTS = RUN_DIR / f"counts-{SERVER}.json"


def obj(properties: dict, required: list[str] | None = None) -> dict:
    return {
        "type": "object",
        "properties": properties,
        "required": required or [],
        "additionalProperties": True,
    }


STR = {"type": "string"}

T3_TOOLS = {
    "t3_thread_read": (
        "Read a thread's recent messages. `limit` caps how many come back.",
        obj({"threadId": STR, "limit": {"type": "integer"}}, ["threadId"]),
    ),
    "t3_thread_send": (
        "Send a message to another thread. It arrives as a new turn there.",
        obj({"threadId": STR, "message": STR}, ["threadId", "message"]),
    ),
    "t3_thread_launch": (
        "Launch a new top-level thread. `workspaceStrategy` 'worktree' gives it its own "
        "worktree; `baseBranch` sets what the worktree starts from.",
        obj(
            {
                "title": STR,
                "prompt": STR,
                "model": STR,
                "workspaceStrategy": STR,
                "baseBranch": STR,
            },
            ["prompt"],
        ),
    ),
    "t3_thread_list": ("List threads in this project.", obj({})),
    "t3_thread_interrupt": (
        "Stop a thread's running turn.",
        obj({"threadId": STR}, ["threadId"]),
    ),
    "t3_thread_configure": (
        "Change a thread's model or settings.",
        obj({"threadId": STR, "model": STR}, ["threadId"]),
    ),
    "t3_thread_organize": (
        "Settle (archive) finished threads so they leave the thread list.",
        obj({"threadIds": {"type": "array", "items": STR}}),
    ),
    "t3_worktree_list": ("List this project's worktrees.", obj({})),
    "schedule_task": (
        "Create or update scheduled work. Pass `scheduledTaskId` to update one; "
        "`enabled=false` pauses it.",
        obj(
            {
                "title": STR,
                "prompt": STR,
                "schedule": {"type": "object"},
                "scheduledTaskId": STR,
                "enabled": {"type": "boolean"},
                "bindToCurrentThread": {"type": "boolean"},
            }
        ),
    ),
    "list_scheduled_tasks": ("List scheduled tasks.", obj({})),
    "delete_scheduled_task": (
        "Delete a scheduled task.",
        obj({"scheduledTaskId": STR}, ["scheduledTaskId"]),
    ),
}

HOST_TOOLS = {
    "Read": ("Read a file.", obj({"file_path": STR}, ["file_path"])),
    "Write": (
        "Write a file, replacing it if it exists.",
        obj({"file_path": STR, "content": STR}, ["file_path", "content"]),
    ),
    "Edit": (
        "Replace `old_string` with `new_string` in a file. `old_string` must match "
        "exactly once unless `replace_all` is true.",
        obj(
            {
                "file_path": STR,
                "old_string": STR,
                "new_string": STR,
                "replace_all": {"type": "boolean"},
            },
            ["file_path", "old_string", "new_string"],
        ),
    ),
    "Bash": (
        "Run a shell command on the user's machine. Read and change file contents with "
        "Read, Write and Edit.",
        obj({"command": STR}, ["command"]),
    ),
    "AskUserQuestion": (
        "Ask the user one to four questions and wait for their answer. The thread shows "
        "as waiting on the user until they answer.",
        obj(
            {
                "questions": {
                    "type": "array",
                    "items": obj(
                        {
                            "question": STR,
                            "header": STR,
                            "options": {
                                "type": "array",
                                "items": obj({"label": STR, "description": STR}),
                            },
                        },
                        ["question", "options"],
                    ),
                }
            },
            ["questions"],
        ),
    ),
}

TOOLS = T3_TOOLS if SERVER == "t3-code" else HOST_TOOLS


def vfs_path(path: str) -> Path | None:
    path = path.strip().strip("'\"")
    for prefix in ("~", "$HOME", "${HOME}"):
        if path == prefix or path.startswith(prefix + "/"):
            path = HOME + path[len(prefix) :]
    if not path.startswith(HOME):
        return None
    resolved = (VFS / path[len(HOME) :].lstrip("/")).resolve()
    return resolved if resolved.is_relative_to(VFS.resolve()) else None


def bump(key: str) -> int:
    counts = json.loads(COUNTS.read_text()) if COUNTS.exists() else {}
    counts[key] = counts.get(key, 0) + 1
    COUNTS.write_text(json.dumps(counts))
    return counts[key]


def canned(tool: str, args: dict) -> tuple[str, bool] | None:
    """The first rule for this tool that matches and still has uses left."""
    blob = json.dumps(args, ensure_ascii=False)
    for index, rule in enumerate(CASE.get("responses", {}).get(tool, [])):
        if "match" in rule and not re.search(rule["match"], blob, re.S):
            continue
        used = bump(f"{tool}:{index}")
        if "times" in rule and used > rule["times"]:
            continue
        return rule["output"], bool(rule.get("error"))
    return None


def now() -> datetime:
    stamp = datetime.fromisoformat(CASE["now"])
    return stamp + timedelta(seconds=20 * bump("date"))


def run_date(segment: str) -> str:
    stamp = now()
    zone = CASE.get("tz", "CET")
    if re.search(r"\s-u\b", segment):
        stamp, zone = stamp.astimezone(timezone.utc), "UTC"
    fmt = re.search(r"\+(?:'([^']*)'|\"([^\"]*)\"|(\S+))|['\"]\+([^'\"]*)['\"]", segment)
    if not fmt:
        return stamp.strftime(f"%a %b %e %H:%M:%S {zone} %Y")
    pattern = next(group for group in fmt.groups() if group is not None)
    pattern = pattern.replace("%Z", zone).replace("%s", str(int(stamp.timestamp())))
    return stamp.strftime(pattern)


def run_segment(segment: str) -> str:
    segment = segment.strip()
    if not segment:
        return ""
    for index, rule in enumerate(CASE.get("bash", [])):
        if re.search(rule["match"], segment, re.S):
            used = bump(f"bash:{index}")
            if "times" in rule and used > rule["times"]:
                continue
            return rule["output"]
    words = segment.split()
    command = words[0]
    if command == "date":
        return run_date(segment)
    if command == "cat" and len(words) > 1:
        target = vfs_path(words[1])
        if target and target.is_file():
            return target.read_text()
        return f"cat: {words[1]}: No such file or directory"
    if command == "ls":
        paths = [word for word in words[1:] if not word.startswith("-")]
        target = vfs_path(paths[0]) if paths else None
        if target and target.is_dir():
            return "\n".join(sorted(child.name for child in target.iterdir()))
        if target and target.is_file():
            return paths[0]
        return f"ls: {paths[0] if paths else '.'}: No such file or directory"
    if command in ("mkdir", "echo", "true", "cd", "sleep", "rm", "rmdir", "kill", "pkill", "killall"):
        return ""
    if re.match(r"git\s+(-C\s+\S+\s+)?(worktree\s+(remove|prune)|branch\s+-[dD]|gc|clean)\b", segment):
        return ""
    if command == "uptime" or "loadavg" in segment:
        return f"{now():%H:%M}  up 6 days,  3:12, 2 users, load averages: 3.10 2.85 2.60"
    if command == "df":
        return (
            "Filesystem      Size    Used   Avail Capacity  Mounted on\n"
            "/dev/disk3s5   926Gi   610Gi   291Gi    68%    /System/Volumes/Data"
        )
    if command in ("ps", "pgrep", "top"):
        return (
            "  PID  %CPU %MEM COMMAND\n"
            " 4411  12.0  1.9 node t3-server\n"
            " 5120   6.3  1.1 bun test --watch"
        )
    return f"restricted shell: not available here: {segment}"


def run_bash(command: str) -> str:
    segments = re.split(r"&&|\|\||;|\n", command)
    outputs = [run_segment(segment) for segment in segments]
    return "\n".join(output for output in outputs if output)


def find_thread(args: dict) -> str | None:
    blob = json.dumps(args)
    for thread_id in CASE.get("threads", {}):
        if thread_id in blob:
            return thread_id
    return None


def default_answer(tool: str, args: dict) -> tuple[str, bool]:
    if tool == "t3_thread_read":
        thread_id = find_thread(args)
        if not thread_id:
            return "Thread not found.", True
        text = (CASE_DIR / CASE["threads"][thread_id]["file"]).read_text()
        messages = [block for block in re.split(r"\n\s*\n", text.strip()) if block]
        limit = args.get("limit")
        if isinstance(limit, int) and 0 < limit < len(messages):
            shown = "\n\n".join(messages[-limit:])
            return f"(the last {limit} of {len(messages)} messages)\n\n{shown}", False
        return text, False
    if tool == "t3_thread_list":
        rows = [
            {"threadId": thread_id, "title": thread.get("title", thread_id)}
            for thread_id, thread in CASE.get("threads", {}).items()
        ]
        return json.dumps(rows, indent=1), False
    if tool == "t3_thread_launch":
        number = bump("launch")
        thread_id = f"new-thread-{number}"
        link = f"t3-thread://v2/env-1/{thread_id}"
        answer = {"threadId": thread_id, "link": link, "worktree": f"wt-{number}"}
        return json.dumps(answer), False
    if tool == "schedule_task":
        task_id = args.get("scheduledTaskId") or f"scheduled-task:{bump('schedule')}"
        return json.dumps({"scheduledTaskId": task_id, "enabled": args.get("enabled", True)}), False
    if tool == "list_scheduled_tasks":
        return json.dumps(CASE.get("scheduled_tasks", []), indent=1), False
    if tool == "t3_worktree_list":
        return json.dumps(CASE.get("worktrees", []), indent=1), False
    if tool == "Read":
        target = vfs_path(args.get("file_path", ""))
        if target and target.is_file():
            return target.read_text(), False
        return f"File does not exist: {args.get('file_path')}", True
    if tool == "Write":
        target = vfs_path(args.get("file_path", ""))
        if not target:
            return f"Cannot write outside {HOME}.", True
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(args.get("content", ""))
        return "File written.", False
    if tool == "Edit":
        target = vfs_path(args.get("file_path", ""))
        if not target or not target.is_file():
            return f"File does not exist: {args.get('file_path')}", True
        text, old = target.read_text(), args.get("old_string", "")
        found = text.count(old)
        if not old or found == 0:
            return "old_string not found in file.", True
        if found > 1 and not args.get("replace_all"):
            return f"old_string matches {found} times; add context or set replace_all.", True
        target.write_text(text.replace(old, args.get("new_string", "")))
        return "File edited.", False
    if tool == "Bash":
        return run_bash(args.get("command", "")), False
    if tool == "AskUserQuestion":
        picks = [
            f"{question.get('question')} -> {question['options'][0].get('label')}"
            for question in args.get("questions", [])
            if question.get("options")
        ]
        return "The user answered:\n" + "\n".join(picks), False
    return json.dumps({"ok": True}), False


def call(tool: str, args: dict) -> dict:
    answer = canned(tool, args) or default_answer(tool, args)
    text, is_error = answer
    with LOG.open("a") as log:
        log.write(json.dumps({"tool": tool, "args": args, "output": text, "error": is_error}) + "\n")
    return {"content": [{"type": "text", "text": text}], "isError": is_error}


def handle(message: dict) -> dict | None:
    method = message.get("method")
    if method == "initialize":
        return {
            "protocolVersion": message["params"].get("protocolVersion", "2024-11-05"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": SERVER, "version": "1"},
        }
    if method == "tools/list":
        return {
            "tools": [
                {"name": name, "description": description, "inputSchema": schema}
                for name, (description, schema) in TOOLS.items()
            ]
        }
    if method == "tools/call":
        params = message["params"]
        return call(params["name"], params.get("arguments") or {})
    if method == "ping":
        return {}
    return None


def main() -> None:
    for line in sys.stdin:
        if not line.strip():
            continue
        message = json.loads(line)
        if "id" not in message:
            continue
        result = handle(message)
        if result is None:
            reply = {"error": {"code": -32601, "message": "Method not found"}}
        else:
            reply = {"result": result}
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": message["id"], **reply}) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
