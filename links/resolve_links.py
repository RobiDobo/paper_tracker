from __future__ import annotations

import argparse
import difflib
import os
import re
import sqlite3
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "papers.db"
USER_AGENT = "paper-tracker-link-resolver/1.0 (personal dissertation research)"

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


def norm_words(s: str | None) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def norm_alnum(s: str | None) -> str:
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def titles_match(target: str, cand: str) -> bool:
    ta, ca = norm_alnum(target), norm_alnum(cand)
    if not ta or not ca:
        return False
    if ta == ca:
        return True
    tw, cw = norm_words(target), norm_words(cand)
    return difflib.SequenceMatcher(None, tw, cw).ratio() >= 0.92


def extract_arxiv_from_doi(doi: str | None) -> str | None:
    if not doi:
        return None
    m = re.search(r"10\.48550/arxiv\.([0-9]+\.[0-9]+(?:v\d+)?)", doi, re.I)
    return m.group(1) if m else None


def search_arxiv(
    session: requests.Session, title: str
) -> tuple[dict | None, bool]:
    words = re.sub(r"[^a-zA-Z0-9\s\-]+", " ", title).split()
    if not words:
        return None, False
    q_str = " ".join(words[:14])
    try:
        resp = session.get(
            "https://export.arxiv.org/api/query",
            params={"search_query": f'ti:"{q_str}"', "max_results": 5},
            timeout=20,
        )
        if resp.status_code != 200:
            print(f"    [arxiv HTTP {resp.status_code}]")
            return None, True
        root = ET.fromstring(resp.text)
    except Exception as exc:
        print(f"    [arxiv error: {exc}]")
        return None, True

    ns = {
        "a": "http://www.w3.org/2005/Atom",
        "x": "http://arxiv.org/schemas/atom",
    }
    for entry in root.findall("a:entry", ns):
        cand_title = entry.findtext("a:title", default="", namespaces=ns)
        if not titles_match(title, cand_title):
            continue
        raw_id = entry.findtext("a:id", default="", namespaces=ns).strip()
        if "/abs/" not in raw_id:
            continue
        arxiv_id = raw_id.split("/abs/", 1)[1].strip()
        pdf_url = None
        for link in entry.findall("a:link", ns):
            if link.attrib.get("title") == "pdf" and link.attrib.get("href"):
                pdf_url = link.attrib["href"].replace("http://", "https://", 1)
                break
        if not pdf_url:
            pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
        doi = entry.findtext("x:doi", default="", namespaces=ns).strip() or None
        return {
            "doi": doi,
            "arxiv_id": arxiv_id,
            "pmcid": None,
            "pdf_url": pdf_url,
            "source": "arxiv_api",
        }, False
    return None, False


def search_openalex(
    session: requests.Session, title: str, mailto: str | None
) -> tuple[dict | None, bool]:
    params: dict[str, str | int] = {"search": title, "per-page": 5}
    if mailto:
        params["mailto"] = mailto
    try:
        resp = session.get(
            "https://api.openalex.org/works",
            params=params,
            timeout=20,
        )
        if resp.status_code != 200:
            print(f"    [openalex HTTP {resp.status_code}]")
            return None, True
        results = resp.json().get("results") or []
    except Exception as exc:
        print(f"    [openalex error: {exc}]")
        return None, True

    for work in results:
        cand_title = work.get("title") or work.get("display_name") or ""
        if not titles_match(title, cand_title):
            continue
        raw_doi = (work.get("doi") or "").strip()
        doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", raw_doi, flags=re.I) or None
        arxiv_id = extract_arxiv_from_doi(doi)
        ids = work.get("ids") or {}
        pmcid = None
        if ids.get("pmcid"):
            m = re.search(r"(PMC\d+)", str(ids["pmcid"]), re.I)
            pmcid = m.group(1).upper() if m else None
        pdf_url = (
            (work.get("best_oa_location") or {}).get("pdf_url")
            or (work.get("primary_location") or {}).get("pdf_url")
            or None
        )
        if not pdf_url and arxiv_id:
            pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
        if not pdf_url and pmcid:
            pdf_url = f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/pdf/"
        if not any((doi, arxiv_id, pmcid, pdf_url)):
            continue
        return {
            "doi": doi,
            "arxiv_id": arxiv_id,
            "pmcid": pmcid,
            "pdf_url": pdf_url,
            "source": "openalex",
        }, False
    return None, False


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-score", type=int, default=7)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--mailto", default=os.environ.get("OPENALEX_EMAIL", ""))
    args = ap.parse_args()

    if args.dry_run:
        conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    else:
        conn = sqlite3.connect(DB_PATH)
        conn.executescript(SCHEMA)

    has_links = (
        conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='paper_links'"
        ).fetchone()
        is not None
    )

    if has_links and not args.force:
        rows = conn.execute(
            """
            SELECT g.final_score, CAST(p.id AS TEXT), p.title
            FROM paper_grades g
            JOIN processed_papers p ON CAST(p.id AS TEXT) = CAST(g.paper_id AS TEXT)
            LEFT JOIN paper_links l ON l.paper_id = CAST(p.id AS TEXT)
            WHERE g.final_score >= ?
              AND (
                l.paper_id IS NULL
                OR (
                  COALESCE(l.pdf_url, '') = ''
                  AND COALESCE(l.arxiv_id, '') = ''
                  AND COALESCE(l.pmcid, '') = ''
                  AND COALESCE(l.doi, '') = ''
                  AND COALESCE(l.source, '') != 'miss'
                )
              )
            ORDER BY g.final_score DESC, p.title
            """,
            (args.min_score,),
        ).fetchall()
    else:
        rows = conn.execute(
            """
            SELECT g.final_score, CAST(p.id AS TEXT), p.title
            FROM paper_grades g
            JOIN processed_papers p ON CAST(p.id AS TEXT) = CAST(g.paper_id AS TEXT)
            WHERE g.final_score >= ?
            ORDER BY g.final_score DESC, p.title
            """,
            (args.min_score,),
        ).fetchall()

    if args.limit > 0:
        rows = rows[: args.limit]

    print(f"Targets to resolve (score >= {args.min_score}): {len(rows)}")
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})

    found_pdf = 0
    found_doi_only = 0
    missed = 0
    errors = 0
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")

    for i, (score, pid, title) in enumerate(rows, 1):
        rec, err_ax = search_arxiv(session, title)
        time.sleep(3.0)
        err_oa = False
        if not rec:
            rec, err_oa = search_openalex(session, title, args.mailto or None)
            time.sleep(0.5)

        if not rec:
            if err_ax or err_oa:
                errors += 1
                print(f"[{i}/{len(rows)}] [{score}] ERR_SKIP | {title[:60]}")
                continue

            missed += 1
            print(f"[{i}/{len(rows)}] [{score}] MISS     | {title[:60]}")
            if not args.dry_run:
                conn.execute(
                    """
                    INSERT INTO paper_links (paper_id, title_norm, source, updated_at)
                    VALUES (?, ?, 'miss', ?)
                    ON CONFLICT(paper_id) DO UPDATE SET
                        source     = CASE
                            WHEN COALESCE(paper_links.pdf_url, '') = ''
                             AND COALESCE(paper_links.arxiv_id, '') = ''
                             AND COALESCE(paper_links.pmcid, '') = ''
                             AND COALESCE(paper_links.doi, '') = ''
                            THEN 'miss'
                            ELSE paper_links.source
                        END,
                        updated_at = excluded.updated_at
                    """,
                    (pid, norm_ws(title), now),
                )
                conn.commit()
            continue

        tag = "PDF" if rec.get("pdf_url") else "DOI_ONLY"
        if rec.get("pdf_url"):
            found_pdf += 1
        else:
            found_doi_only += 1
        shown = rec.get("pdf_url") or f"https://doi.org/{rec['doi']}"
        print(f"[{i}/{len(rows)}] [{score}] {tag:8s} | {title[:48]:48s} -> {shown}")

        if not args.dry_run:
            conn.execute(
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
                    source     = excluded.source,
                    updated_at = excluded.updated_at
                """,
                (
                    pid,
                    norm_ws(title),
                    rec.get("doi"),
                    rec.get("arxiv_id"),
                    rec.get("pmcid"),
                    rec.get("pdf_url"),
                    rec["source"],
                    now,
                ),
            )
            conn.commit()

    conn.close()
    print(f"\n[DONE] pdf={found_pdf} | doi_only={found_doi_only} | missed={missed} | errors={errors}")


if __name__ == "__main__":
    main()