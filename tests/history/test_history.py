import runpy
import sqlite3
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "skills/reflect-on-history/scripts/history.py"
matches = runpy.run_path(str(SCRIPT))["matches"]


def test_pairs_only_human_turns_in_the_same_thread():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE projection_projects(project_id, title);
        INSERT INTO projection_projects VALUES (1, 'App');
        CREATE TABLE orchestration_v2_projection_threads(thread_id, title, project_id, payload_json);
        INSERT INTO orchestration_v2_projection_threads VALUES
            ('a', 'Root', 1, '{}'), ('b', 'Child', 1, '{"lineage":{"rootThreadId":"a"}}');
        CREATE TABLE orchestration_v2_projection_messages(message_id, thread_id, created_at, role, payload_json);
        INSERT INTO orchestration_v2_projection_messages VALUES
            (1, 'a', '2025-01-01', 'user', '{"createdBy":"user","text":"Show me"}'),
            (2, 'a', '2025-01-02', 'user', '{"createdBy":"agent","text":"Show me"}'),
            (3, 'a', '2025-01-03', 'user', '{"createdBy":"user","text":"Show me inline"}'),
            (4, 'b', '2025-01-04', 'user', '{"createdBy":"user","text":"Show me"}');
    """)
    hits = list(matches(db, "show me", "app"))
    assert [h["following"] for h in hits] == ["Show me inline", None, None]
    assert {h["root"] for h in hits} == {"a"}
    assert list(matches(db, since="2025-01-04")) == hits[-1:]
    assert not list(matches(db, project="Elsewhere"))
