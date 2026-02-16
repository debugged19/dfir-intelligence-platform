import os
import sqlite3
from backend.timeline.timeline_builder import TimelineBuilder
from utils.load_logs import load_logs_from_file

DB_PATH = "dfir.db"


def create_case(case_id):
    os.makedirs(f"cases/{case_id}/evidence", exist_ok=True)
    return case_id


def ingest_logs(case_id, file_path):
    events = load_logs_from_file(file_path)

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    for e in events:
        c.execute("""
        INSERT INTO events (case_id, timestamp, event_type, source, details)
        VALUES (?, ?, ?, ?, ?)
        """, (
            case_id,
            e.get("timestamp"),
            e.get("event_type"),
            e.get("source"),
            str(e.get("details", ""))
        ))

    conn.commit()
    conn.close()


def get_case_events(case_id):
    tb = TimelineBuilder()
    return tb.build_timeline(case_id)
