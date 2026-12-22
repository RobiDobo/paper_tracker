import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

root = Path(".")
print(root.resolve())
db_files = sorted(
    p for p in [*root.glob("*.db"), *root.glob("*.sqlite"), *root.glob("*.sqlite3")]
    if ".backup_" not in p.name
)

if len(db_files) != 1:
    print("Found DB files:", [str(p) for p in db_files])
    raise SystemExit("Expected 1 DB file in repo root — set db_path manually.")

db_path = db_files[0]
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_path = db_path.with_name(f"{db_path.stem}.backup_{stamp}{db_path.suffix}")

with closing(sqlite3.connect(db_path)) as src, closing(sqlite3.connect(backup_path)) as dst:
    src.backup(dst, pages=100)
    check = dst.execute("PRAGMA quick_check").fetchall()
    if check != [("ok",)]:
        raise RuntimeError(f"Backup integrity check failed: {check}")
print(f"Backup OK: {backup_path}")

with closing(sqlite3.connect(db_path)) as conn:
    tables = [
        r[0] for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        )
    ]
    print("Tables:", tables)
    for t in tables:
        print(f"\n--- Schema: {t} ---")
        for row in conn.execute(f'PRAGMA table_info("{t}")'):
            print(" ", row)
        count = conn.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
        print(f"Row count: {count}")
        print("Sample rows:")
        for row in conn.execute(f'SELECT * FROM "{t}" LIMIT 3'):
            print(" ", row)

    if "processed_papers" in tables:
        existing = {r[1] for r in conn.execute('PRAGMA table_info("processed_papers")')}
        migrations = [
            ("category", "TEXT"),
            ("relevance_score", "INTEGER CHECK(relevance_score BETWEEN 1 AND 10)"),
            ("relevance_reason", "TEXT"),
            ("summary_path", "TEXT"),
        ]
        added = []
        for col, col_type in migrations:
            if col not in existing:
                conn.execute(f'ALTER TABLE "processed_papers" ADD COLUMN "{col}" {col_type}')
                added.append(col)
        conn.execute(
            'CREATE INDEX IF NOT EXISTS idx_cat_score '
            'ON "processed_papers" (category, relevance_score DESC)'
        )
        conn.commit()
        print("\nAdded columns:", added if added else "None (already migrated)")

summaries = sorted(Path("summaries").glob("*.md")) if Path("summaries").exists() else []
print(f"\nSummary .md files in summaries/: {len(summaries)}")
for p in summaries[:5]:
    print(" ", p.name)