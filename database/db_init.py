import sqlite3

def init_db():
    conn = sqlite3.connect("dfir.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        case_id TEXT,
        timestamp TEXT,
        event_type TEXT,
        source TEXT,
        details TEXT
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
