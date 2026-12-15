"""Find human prompts across the local T3 archive without exporting transcripts."""

import argparse
from datetime import date
import json
from pathlib import Path
import sqlite3


def matches(db, phrase="", project=None, since=""):
    rows = db.execute(
        """
        SELECT m.thread_id, t.title, p.title, m.created_at,
               json_extract(t.payload_json, '$.lineage.rootThreadId'),
               json_extract(m.payload_json, '$.text')
        FROM orchestration_v2_projection_messages m
        LEFT JOIN orchestration_v2_projection_threads t USING (thread_id)
        LEFT JOIN projection_projects p USING (project_id)
        WHERE m.role = 'user' AND json_extract(m.payload_json, '$.createdBy') = 'user'
          AND m.created_at >= ? AND (? IS NULL OR p.title = ? COLLATE NOCASE)
        ORDER BY m.thread_id, m.created_at, m.message_id
        """,
        (since, project, project),
    )
    needle = phrase.casefold()
    previous = None
    for thread, title, name, created, root, body in rows:
        body = body or ""
        if previous:
            yield dict(previous, following=body if previous["thread"] == thread else None)
        previous = None
        if needle in body.casefold():
            previous = dict(thread=thread, root=root or thread, title=title,
                            project=name, at=created, prompt=body)
    if previous:
        yield dict(previous, following=None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phrase", nargs="?", default="")
    parser.add_argument("--project")
    parser.add_argument("--since", type=date.fromisoformat)
    parser.add_argument("--db", type=Path, default=Path.home() / ".t3/userdata/statev2.sqlite")
    args = parser.parse_args()
    try:
        db = sqlite3.connect(args.db.resolve().as_uri() + "?mode=ro", uri=True)
        for hit in matches(db, args.phrase, args.project, str(args.since or "")):
            print(json.dumps(hit, ensure_ascii=False))
    except sqlite3.Error as error:
        parser.exit(1, f"Cannot read local T3 history ({error}). Use T3 thread tools.\n")
