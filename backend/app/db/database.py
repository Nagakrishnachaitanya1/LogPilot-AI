import sqlite3
from datetime import datetime

from app.schemas.incident import Severity


def create_table() -> None:
    connection = sqlite3.connect("logpilot.db")
    try:
        cursor = connection.cursor()
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS incidents(
                id INTEGER PRIMARY KEY,
                log_text TEXT,
                analysis TEXT,
                created_at TEXT
            )"""
        )
        connection.commit()
    finally:
        connection.close()


def insert(log_text: str, analysis: str) -> None:
    connection = sqlite3.connect("logpilot.db")
    try:
        cursor = connection.cursor()
        cursor.execute(
            """INSERT INTO incidents (log_text, analysis, created_at)
            VALUES (?, ?, ?)""",
            (log_text, analysis, datetime.now().isoformat()),
        )
        connection.commit()
    finally:
        connection.close()


def retrieve_all(
    limit: int,
    offset: int,
    severity: Severity | None = None,
) -> list[tuple]:
    connection = sqlite3.connect("logpilot.db")
    try:
        cursor = connection.cursor()

        if severity is None:
            cursor.execute(
                """SELECT *
                FROM incidents
                ORDER BY id ASC
                LIMIT ?
                OFFSET ?""",
                (limit, offset),
            )
            return cursor.fetchall()

        cursor.execute(
            """SELECT *
            FROM incidents
            WHERE json_extract(analysis, '$.severity') = ?
            ORDER BY id ASC
            LIMIT ?
            OFFSET ?""",
            (severity.value, limit, offset),
        )
        return cursor.fetchall()
    finally:
        connection.close()


def retrieve_by_id(incident_id: int) -> tuple | None:
    connection = sqlite3.connect("logpilot.db")
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT * FROM incidents WHERE id = ?",
            (incident_id,),
        )
        return cursor.fetchone()
    finally:
        connection.close()


def count_all(severity: Severity | None = None) -> int:
    connection = sqlite3.connect("logpilot.db")
    try:
        cursor = connection.cursor()

        if severity is None:
            cursor.execute("SELECT COUNT(*) FROM incidents")
        else:
            cursor.execute(
                """SELECT COUNT(*)
                FROM incidents
                WHERE json_extract(analysis, '$.severity') = ?""",
                (severity.value,),
            )

        return cursor.fetchone()[0]
    finally:
        connection.close()


def test_json_extract() -> list[tuple]:
    connection = sqlite3.connect("logpilot.db")
    try:
        cursor = connection.cursor()
        cursor.execute(
            """SELECT id, json_extract(analysis, '$.severity')
            FROM incidents"""
        )
        return cursor.fetchall()
    finally:
        connection.close()


if __name__ == "__main__":
    print(test_json_extract())
