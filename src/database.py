
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "sentinelx.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            hostname TEXT NOT NULL,
            risk_score INTEGER NOT NULL,
            risk_level TEXT NOT NULL,
            analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(result):
    connection = get_connection()

    connection.execute("""
        INSERT INTO analysis_history
        (url, hostname, risk_score, risk_level)
        VALUES (?, ?, ?, ?)
    """, (
        result["url"],
        result["features"]["hostname"],
        result["risk"]["score"],
        result["risk"]["level"]
    ))

    connection.commit()
    connection.close()


def get_history():
    connection = get_connection()

    records = connection.execute("""
        SELECT * FROM analysis_history
        ORDER BY analyzed_at DESC
    """).fetchall()

    connection.close()

    return records


def get_dashboard_stats():
    connection = get_connection()

    stats = connection.execute("""
        SELECT
            COUNT(*) AS total,
            SUM(CASE WHEN risk_level = 'High' THEN 1 ELSE 0 END) AS high,
            SUM(CASE WHEN risk_level = 'Medium' THEN 1 ELSE 0 END) AS medium,
            SUM(CASE WHEN risk_level = 'Low' THEN 1 ELSE 0 END) AS low
        FROM analysis_history
    """).fetchone()

    connection.close()

    return dict(stats)
