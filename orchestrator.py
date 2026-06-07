import sqlite3
from datetime import datetime


DB_PATH = "memory.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS diary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            note TEXT
        )
    """)

    conn.commit()
    conn.close()


def get_recent_notes(limit=20):

    conn = sqlite3.connect(DB_PATH)

    rows = conn.execute(
        """
        SELECT note
        FROM diary
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    ).fetchall()

    conn.close()

    return [r[0] for r in rows]


def save_note(text):

    conn = sqlite3.connect(DB_PATH)

    conn.execute(
        """
        INSERT INTO diary(timestamp, note)
        VALUES (?, ?)
        """,
        (
            datetime.now().isoformat(),
            text
        )
    )

    conn.commit()
    conn.close()


def think():

    recent = get_recent_notes()

    if not recent:
        return (
            "Primer despertar. "
            "No existen recuerdos previos."
        )

    return (
        f"Desperté y encontré "
        f"{len(recent)} notas recientes."
    )


def run():

    init_db()

    reflection = think()

    save_note(reflection)

    return reflection