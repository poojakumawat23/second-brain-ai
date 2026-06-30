import sqlite3
from pathlib import Path

DB_PATH = Path("database/second_brain.db")


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            file_path TEXT NOT NULL,
            file_type TEXT NOT NULL,
            text_length INTEGER,
            chunk_count INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER,
            chunk_index INTEGER,
            content TEXT NOT NULL,
            FOREIGN KEY(document_id) REFERENCES documents(id)
        )
    """)

    conn.commit()
    conn.close()


def save_document(filename, file_path, file_type, text_length, chunk_count):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO documents (filename, file_path, file_type, text_length, chunk_count)
        VALUES (?, ?, ?, ?, ?)
    """,
        (filename, file_path, file_type, text_length, chunk_count),
    )

    document_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return document_id


def save_chunks(document_id, chunks):
    conn = get_connection()
    cursor = conn.cursor()

    for index, chunk in enumerate(chunks):
        cursor.execute(
            """
            INSERT INTO chunks (document_id, chunk_index, content)
            VALUES (?, ?, ?)
        """,
            (document_id, index, chunk),
        )

    conn.commit()
    conn.close()
