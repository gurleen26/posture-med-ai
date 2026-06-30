import sqlite3
import json
from datetime import datetime

DB_NAME = "posturemed.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS sessions (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patient_name TEXT,

    patient_id TEXT,

    age INTEGER,

    gender TEXT,

    session_number TEXT,

    timestamp TEXT,

    exercise TEXT,

    status TEXT,

    score INTEGER,

    severity TEXT,

    confidence INTEGER,

    angles TEXT,

    issues TEXT,

    ai_feedback TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_session(

    patient_name,

    patient_id,

    age,

    gender,

    session_number,

    exercise,

    analysis,

    angles,

    ai_feedback=""

):

    conn = sqlite3.connect(DB_NAME)

    conn.execute(
        """
        INSERT INTO sessions (

    patient_name,

    patient_id,

    age,

    gender,

    session_number,

    timestamp,

    exercise,

    status,

    score,

    severity,

    confidence,

    angles,

    issues,

    ai_feedback

)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,

        (
            
        patient_name,

        patient_id,

        age,

        gender,

        session_number,

        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        exercise,

        analysis.get("status"),

        analysis.get("score"),

        analysis.get("severity"),

        analysis.get("confidence"),

        json.dumps(angles),

        json.dumps(analysis.get("issues", [])),

        ai_feedback
        )
    )

    conn.commit()

    conn.close()


def get_sessions(limit=50):

    conn = sqlite3.connect(DB_NAME)

    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        """
        SELECT *
        FROM sessions
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    ).fetchall()

    conn.close()

    sessions = []

    for row in rows:

        sessions.append({
            "id": row["id"],

            "patient_name": row["patient_name"],

            "patient_id": row["patient_id"],

            "age": row["age"],

            "gender": row["gender"],

            "session_number": row["session_number"],

            "timestamp": row["timestamp"],

            "exercise": row["exercise"],

            "status": row["status"],

            "score": row["score"],

            "severity": row["severity"],

            "confidence": row["confidence"],

            "angles": json.loads(row["angles"]or "{}"),

            "issues": json.loads(row["issues"]or "[]"),

            "ai_feedback": row["ai_feedback"]

        })

    return sessions