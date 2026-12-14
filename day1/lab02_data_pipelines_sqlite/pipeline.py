"""Lab 02: CSV -> SQLite FTS5 multilingual terminology pipeline."""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path


def create_terms_db(db_path: str | Path = ":memory:") -> sqlite3.Connection:
    """Create SQLite tables and an FTS5 virtual table for bilingual term lookup."""
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS glossary_terms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            term_en TEXT NOT NULL,
            term_kk TEXT NOT NULL,
            term_ru TEXT NOT NULL,
            category TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE VIRTUAL TABLE IF NOT EXISTS glossary_fts USING fts5(
            term_en, term_kk, term_ru, category,
            content='glossary_terms', content_rowid='id'
        )
        """
    )
    return conn


def load_csv_into_db(conn: sqlite3.Connection, csv_path: str | Path) -> int:
    """Load UTF-8 CSV rows into glossary_terms and sync the FTS5 index."""
    rows: list[tuple[str, str, str, str]] = []
    with Path(csv_path).open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for item in reader:
            rows.append(
                (
                    item["term_en"].strip(),
                    item["term_kk"].strip(),
                    item["term_ru"].strip(),
                    item["category"].strip(),
                )
            )
    with conn:
        conn.executemany(
            "INSERT INTO glossary_terms (term_en, term_kk, term_ru, category) VALUES (?, ?, ?, ?)",
            rows,
        )
        conn.execute("INSERT INTO glossary_fts(glossary_fts) VALUES('rebuild')")
    return len(rows)


def search_terms(conn: sqlite3.Connection, query: str) -> list[dict[str, str]]:
    """Search English, Kazakh, and Russian glossary entries via SQLite FTS5."""
    cleaned = query.strip()
    if not cleaned:
        return []
    cursor = conn.execute(
        """
        SELECT g.term_en, g.term_kk, g.term_ru, g.category
        FROM glossary_fts f
        JOIN glossary_terms g ON g.id = f.rowid
        WHERE glossary_fts MATCH ?
        ORDER BY rank
        """,
        (cleaned,),
    )
    return [dict(row) for row in cursor.fetchall()]
