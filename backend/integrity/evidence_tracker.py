import sqlite3
from hash_utils import calculate_hash

DB_PATH = "dfir.db"

def store_evidence(file_path):
    file_hash = calculate_hash(file_path)

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS evidence (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        file_path TEXT,
        file_hash TEXT
    )
    """)

    c.execute("""
    INSERT INTO evidence (file_path, file_hash)
    VALUES (?, ?)
    """, (file_path, file_hash))

    conn.commit()
    conn.close()

    print("Evidence stored with hash:", file_hash)


def get_all_evidence():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("SELECT file_path, file_hash FROM evidence")
    rows = c.fetchall()

    conn.close()
    return rows
