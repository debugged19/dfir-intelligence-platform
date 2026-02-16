import sqlite3

DB_PATH = "dfir.db"

class TimelineBuilder:
    """
    Builds a chronological forensic timeline from stored events.
    """

    def fetch_events(self, case_id):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()

        c.execute("""
        SELECT timestamp, event_type, source, details
        FROM events
        WHERE case_id = ?
        ORDER BY timestamp ASC
        """, (case_id,))

        rows = c.fetchall()
        conn.close()

        events = []

        for r in rows:
            events.append({
                "timestamp": r[0],
                "event_type": r[1],
                "source": r[2],
                "details": r[3]
            })

        return events

    def build_timeline(self, case_id):
        return self.fetch_events(case_id)
