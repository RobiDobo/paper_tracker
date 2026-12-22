import sqlite3
from pathlib import Path

DB_NAME = str(Path(__file__).resolve().parent.parent / "papers.db")

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS processed_papers (
            id TEXT PRIMARY KEY,
            title TEXT,
            status TEXT,
            date_processed TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            category TEXT,
            relevance_score INTEGER CHECK(relevance_score BETWEEN 1 AND 10),
            relevance_reason TEXT,
            summary_path TEXT
        )
    """)
    existing = {row[1] for row in cursor.execute("PRAGMA table_info(processed_papers)")}
    migrations = [
        ("status", "TEXT"),
        ("category", "TEXT"),
        ("relevance_score", "INTEGER CHECK(relevance_score BETWEEN 1 AND 10)"),
        ("relevance_reason", "TEXT"),
        ("summary_path", "TEXT"),
    ]
    for col, col_type in migrations:
        if col not in existing:
            cursor.execute(f'ALTER TABLE processed_papers ADD COLUMN "{col}" {col_type}')
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_cat_score "
        "ON processed_papers (category, relevance_score DESC)"
    )
    conn.commit()
    conn.close()


def is_paper_processed(paper_id, title=None):
    if not paper_id and not title:
        return False
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        if paper_id:
            cursor.execute("SELECT 1 FROM processed_papers WHERE id = ?", (paper_id,))
            if cursor.fetchone():
                return True
        if title:
            cursor.execute("SELECT 1 FROM processed_papers WHERE title = ?", (title,))
            if cursor.fetchone():
                return True
        return False
    finally:
        conn.close()


def mark_paper_processed(paper_id, title, status):
    if not paper_id:
        return
    conn = sqlite3.connect(DB_NAME)
    try:
        conn.execute(
            """
            INSERT INTO processed_papers (id, title, status)
            VALUES (?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                title = excluded.title,
                status = excluded.status
            """,
            (paper_id, title, status),
        )
        conn.commit()
    finally:
        conn.close()


def update_paper_classification(paper_id, category, relevance_score, relevance_reason, summary_path):
    conn = sqlite3.connect(DB_NAME)
    try:
        conn.execute(
            """
            UPDATE processed_papers
            SET category = ?,
                relevance_score = ?,
                relevance_reason = ?,
                summary_path = ?
            WHERE id = ?
            """,
            (category, relevance_score, relevance_reason, summary_path, paper_id),
        )
        conn.commit()
    finally:
        conn.close()


def get_accepted_and_rejected():
    """Fetches high-relevance accepted titles and false-positive/rejected titles for agent_queries.py."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        scored_yes_count = cursor.execute(
            "SELECT COUNT(*) FROM processed_papers WHERE relevance_score >= 7"
        ).fetchone()[0]

        if scored_yes_count >= 5:
            cursor.execute(
                """
                SELECT title FROM (
                    SELECT title FROM processed_papers
                    WHERE relevance_score >= 7
                    ORDER BY date_processed DESC
                    LIMIT 50
                )
                ORDER BY RANDOM()
                LIMIT 15
                """
            )
            accepted = [row[0] for row in cursor.fetchall()]
        else:
            cursor.execute(
                "SELECT title FROM processed_papers WHERE status = 'YES' "
                "ORDER BY date_processed DESC LIMIT 15"
            )
            accepted = [row[0] for row in cursor.fetchall()]

        # Mix recent false positives (YES scored <= 3) with explicit NOs to curb query drift
        cursor.execute(
            """
            SELECT title FROM (
                SELECT title FROM processed_papers
                WHERE status = 'YES' AND relevance_score IS NOT NULL AND relevance_score <= 3
                ORDER BY date_processed DESC
                LIMIT 40
            )
            ORDER BY RANDOM()
            LIMIT 8
            """
        )
        false_positives = [row[0] for row in cursor.fetchall()]

        remaining = 15 - len(false_positives)
        cursor.execute(
            "SELECT title FROM processed_papers WHERE status = 'NO' "
            "ORDER BY date_processed DESC LIMIT ?",
            (remaining,),
        )
        rejected = false_positives + [row[0] for row in cursor.fetchall()]
        return accepted, rejected
    finally:
        conn.close()


def get_recent_titles(limit=30):
    """Kept for backwards compatibility."""
    conn = sqlite3.connect(DB_NAME)
    try:
        cursor = conn.execute(
            "SELECT title FROM processed_papers ORDER BY date_processed DESC LIMIT ?",
            (limit,),
        )
        return [row[0] for row in cursor.fetchall()]
    finally:
        conn.close()