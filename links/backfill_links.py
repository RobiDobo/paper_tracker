from __future__ import annotations

import argparse
import json
import re
import sqlite3
import subprocess
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "papers.db"
META_PATH = ROOT / "papers_metadata.json"

SCHEMA = """
CREATE TABLE IF NOT EXISTS paper_links (
    paper_id   TEXT PRIMARY KEY,
    title_norm TEXT,
    doi        TEXT,
    arxiv_id   TEXT,
    pmcid      TEXT,
    pdf_url    TEXT,
    source     TEXT,
    updated_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_paper_links_title ON paper_links(title_norm);
"""


def norm_ws(s: str | None) -> str:
    return " ".join((s or "").split()).lower()


def norm_alnum(s: str | None) -> str:
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def add_item(
    item: dict,
    source: str,
    by_ws: dict[str, dict],
    by_alnum: dict[str, dict],
    alnum_seen_ws: dict[str, str],
) -> None:
    if not isinstance(item, dict):
        return
    title = item.get("title")
    ws = norm_ws(title)
    if not ws:
        return
    fields = ("doi", "arxiv_id", "pmcid", "pdf_url")
    cleaned = {
        k: (str(item[k]).strip() if item.get(k) is not None else "")
        for k in fields
    }
    if not any(cleaned.values()):
        return

    dst = by_ws.setdefault(ws, {"source": source})
    for k, v in cleaned.items():
        if v and not dst.get(k):
            dst[k] = v

    an = norm_alnum(title)
    if an:
        prev = alnum_seen_ws.get(an)
        if prev is None:
            alnum_seen_ws[an] = ws
            by_alnum[an] = dst
        elif prev != ws:
            by_alnum.pop(an, None)  # skip ambiguous punctuation-stripped keys


def load_json_list(raw: bytes) -> list[dict]:
    try:
        data = json.loads(raw.decode("utf-8", "replace"))
    except Exception:
        return []
    return data if isinstance(data, list) else []


def collect_links(current_only: bool) -> tuple[dict[str, dict], dict[str, dict], int]:
    by_ws: dict[str, dict] = {}
    by_alnum: dict[str, dict] = {}
    alnum_seen_ws: dict[str, str] = {}
    commits_scanned = 0

    if META_PATH.exists():
        for item in load_json_list(META_PATH.read_bytes()):
            add_item(item, "metadata_queue", by_ws, by_alnum, alnum_seen_ws)

    if not current_only:
        revs = subprocess.check_output(
            ["git", "log", "--format=%H", "--", "papers_metadata.json"],
            cwd=ROOT,
            text=True,
        ).splitlines()
        commits_scanned = len(revs)
        for rev in revs:
            proc = subprocess.run(
                ["git", "show", f"{rev}:papers_metadata.json"],
                cwd=ROOT,
                capture_output=True,
            )
            if proc.returncode != 0:
                continue
            for item in load_json_list(proc.stdout):
                add_item(item, "git_history", by_ws, by_alnum, alnum_seen_ws)

    return by_ws, by_alnum, commits_scanned


def best_url(rec: dict | None) -> str | None:
    if not rec:
        return None
    if rec.get("pdf_url"):
        return rec["pdf_url"]
    if rec.get("arxiv_id"):
        return f"https://arxiv.org/pdf/{rec['arxiv_id']}.pdf"
    if rec.get("pmcid"):
        return f"https://pmc.ncbi.nlm.nih.gov/articles/{rec['pmcid']}/pdf/"
    if rec.get("doi"):
        d = rec["doi"]
        return d if d.startswith("http") else f"https://doi.org/{d}"
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--current-only", action="store_true")
    args = ap.parse_args()

    by_ws, by_alnum, commits = collect_links(args.current_only)
    print(f"Commits scanned : {commits} | Unique titled entries: {len(by_ws)}")

    if args.dry_run:
        conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    else:
        conn = sqlite3.connect(DB_PATH)
        conn.executescript(SCHEMA)

    papers = conn.execute("SELECT CAST(id AS TEXT), title FROM processed_papers").fetchall()
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")

    matched = 0
    matched_ids: dict[str, dict] = {}
    upserts = []
    for pid, title in papers:
        ws = norm_ws(title)
        rec = by_ws.get(ws) or by_alnum.get(norm_alnum(title))
        if not rec:
            continue
        matched += 1
        matched_ids[pid] = rec
        upserts.append((
            pid,
            ws,
            rec.get("doi"),
            rec.get("arxiv_id"),
            rec.get("pmcid"),
            rec.get("pdf_url"),
            rec.get("source", "git_history"),
            now,
        ))

    if not args.dry_run and upserts:
        conn.executemany(
            """
            INSERT INTO paper_links
                (paper_id, title_norm, doi, arxiv_id, pmcid, pdf_url, source, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(paper_id) DO UPDATE SET
                title_norm = excluded.title_norm,
                doi        = COALESCE(NULLIF(excluded.doi, ''), paper_links.doi),
                arxiv_id   = COALESCE(NULLIF(excluded.arxiv_id, ''), paper_links.arxiv_id),
                pmcid      = COALESCE(NULLIF(excluded.pmcid, ''), paper_links.pmcid),
                pdf_url    = COALESCE(NULLIF(excluded.pdf_url, ''), paper_links.pdf_url),
                source     = CASE
                    WHEN paper_links.source IS NULL OR paper_links.source IN ('', 'miss')
                    THEN excluded.source
                    ELSE paper_links.source
                END,
                updated_at = excluded.updated_at
            """,
            upserts,
        )
        conn.commit()

    prefix = "[DRY RUN] " if args.dry_run else ""
    print(f"{prefix}Matched processed_papers: {matched}/{len(papers)}")

    if not args.current_only:
        top = conn.execute(
            """
            SELECT g.final_score, CAST(p.id AS TEXT), p.title
            FROM paper_grades g
            JOIN processed_papers p ON CAST(p.id AS TEXT) = CAST(g.paper_id AS TEXT)
            WHERE g.final_score >= 7
            ORDER BY g.final_score DESC, p.title
            """
        ).fetchall()
        hits = 0
        print("\nScore >= 7 coverage:")
        for score, pid, title in top:
            url = best_url(matched_ids.get(pid))
            if url:
                hits += 1
            print(f"  [{score}] {title[:52]:52s} -> {url or 'MISSING'}")
        print(f"Top hits recovered: {hits}/{len(top)}")

    conn.close()


if __name__ == "__main__":
    main()