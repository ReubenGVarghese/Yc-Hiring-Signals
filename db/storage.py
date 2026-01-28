import sqlite3
from datetime import date

DB_NAME = "jobs.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS job_snapshots (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_id INTEGER,
        title TEXT,
        location TEXT,
        department TEXT,
        snapshot_date TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_job(company_id, title, location, department):
    conn = get_connection()
    c = conn.cursor()

    c.execute("""
    INSERT INTO job_snapshots (company_id, title, location, department, snapshot_date)
    VALUES (?, ?, ?, ?, ?)
    """, (company_id, title, location, department, date.today().isoformat()))

    conn.commit()
    conn.close()

def get_job_count(company_id, days_ago):
    conn = get_connection()
    c = conn.cursor()

    c.execute("""
    SELECT COUNT(*) FROM job_snapshots
    WHERE company_id = ?
      AND snapshot_date >= date('now', ?)
    """, (company_id, f"-{days_ago} days"))

    count = c.fetchone()[0]
    conn.close()
    return count
