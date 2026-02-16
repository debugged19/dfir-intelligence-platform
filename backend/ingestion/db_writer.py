import sqlite3

DB_PATH = "dfir.db"

def insert_events(events):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    for e in events:
        c.execute("""
        INSERT INTO events (timestamp, event_type, source, details)
        VALUES (?, ?, ?, ?)
        """, (
            e.get("timestamp"),
            e.get("event_type"),
            e.get("source", "unknown"),
            str(e)
        ))

    conn.commit()
    conn.close()


# Simple test
if __name__ == "__main__":
    sample_events = [
        {"timestamp": "10:00", "event_type": "admin_login", "source": "system"},
        {"timestamp": "10:05", "event_type": "suspicious_process", "source": "endpoint"},
        {"timestamp": "10:10", "event_type": "external_connection", "source": "network"}
    ]

    insert_events(sample_events)
    print("Events inserted into database.")
