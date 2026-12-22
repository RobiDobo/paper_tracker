from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import requests

from db.db_manager import DB_NAME

ROOT = Path(__file__).resolve().parent.parent
METADATA_PATH = ROOT / "papers_metadata.json"
DEFAULT_OUT_DIR = ROOT / "downloads"
USER_AGENT = "paper-tracker-fetcher/1.0 (personal dissertation research)"


@dataclass
class PaperCandidate:
    paper_id: str
    title: str
    score: int
    category: str
    summary_path: str
    doi: str = ""
    arxiv_id: str = ""
    pmcid: str = ""
    pdf_url: str = ""
    resolved_url: str = ""
    link_source: str = ""
    local_path: str = ""
    status: str = "pending"   # pending | downloaded | exists | manual_needed | error
    note: str = ""


def normalize_title(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def safe_filename(text: str, max_len: int = 80) -> str:
    return re.sub(r"[^a-zA-Z0-9_\-]+", "_", (text or "paper")).strip("_")[:max_len]


def format_doi_url(doi: str) -> str:
    d = (doi or "").strip()
    if not d:
        return ""
    return d if d.startswith("http") else f"https://doi.org/{d}"


def resolve_pdf_url(meta: dict) -> str:
    raw_pdf = str(meta.get("pdf_url") or "").strip()
    if raw_pdf:
        m = re.match(r"https?://arxiv\.org/abs/([^\s?#]+)", raw_pdf, re.IGNORECASE)
        if m:
            return f"https://arxiv.org/pdf/{m.group(1).removesuffix('.pdf')}.pdf"
        return raw_pdf

    arxiv_id = str(meta.get("arxiv_id") or "").strip()
    if arxiv_id:
        clean_id = re.sub(r"^arxiv:\s*", "", arxiv_id, flags=re.IGNORECASE)
        clean_id = re.sub(r"^https?://arxiv\.org/(?:abs|pdf)/", "", clean_id, flags=re.IGNORECASE)
        clean_id = clean_id.removesuffix(".pdf").strip()
        if clean_id:
            return f"https://arxiv.org/pdf/{clean_id}.pdf"

    pmcid = str(meta.get("pmcid") or "").strip()
    if pmcid:
        clean_pmc = pmcid if pmcid.upper().startswith("PMC") else f"PMC{pmcid}"
        return f"https://pmc.ncbi.nlm.nih.gov/articles/{clean_pmc}/pdf/"

    return ""


def has_table(conn: sqlite3.Connection, name: str) -> bool:
    row = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?",
        (name,),
    ).fetchone()
    return row is not None


def load_metadata_index(metadata_path: Path = METADATA_PATH) -> tuple[dict[str, dict], dict[str, dict]]:
    if not metadata_path.is_file():
        return {}, {}
    raw = json.loads(metadata_path.read_text(encoding="utf-8"))
    entries = raw if isinstance(raw, list) else raw.get("papers", [])

    by_norm: dict[str, dict] = {}
    by_prefix: dict[str, dict] = {}
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        title = entry.get("title") or ""
        norm = normalize_title(title)
        if norm:
            by_norm[norm] = entry
            by_prefix[norm[:50]] = entry
    return by_norm, by_prefix


def get_ranked_candidates(
    min_score: int = 7,
    limit: int = 25,
    category_filter: str = "",
    db_path: str = DB_NAME,
    metadata_path: Path = METADATA_PATH,
    include_unrescored: bool = False,
) -> list[PaperCandidate]:
    by_norm, by_prefix = load_metadata_index(metadata_path)
    conn = sqlite3.connect(db_path)
    try:
        has_grades = has_table(conn, "paper_grades")
        has_links = has_table(conn, "paper_links")

        if has_grades and not include_unrescored:
            score_expr = "g.final_score"
            grades_join = "JOIN paper_grades g ON CAST(g.paper_id AS TEXT) = CAST(p.id AS TEXT)"
        elif has_grades:
            score_expr = "COALESCE(g.final_score, p.relevance_score)"
            grades_join = "LEFT JOIN paper_grades g ON CAST(g.paper_id AS TEXT) = CAST(p.id AS TEXT)"
        else:
            score_expr = "p.relevance_score"
            grades_join = ""

        if has_links:
            link_cols = "l.doi, l.arxiv_id, l.pmcid, l.pdf_url, l.source"
            links_join = "LEFT JOIN paper_links l ON l.paper_id = CAST(p.id AS TEXT)"
        else:
            link_cols = "NULL, NULL, NULL, NULL, NULL"
            links_join = ""

        sql = f"""
            SELECT
                CAST(p.id AS TEXT),
                p.title,
                {score_expr} AS score,
                p.category,
                p.summary_path,
                {link_cols}
            FROM processed_papers p
            {grades_join}
            {links_join}
            WHERE {score_expr} IS NOT NULL AND {score_expr} >= ?
        """
        params: list = [min_score]
        if category_filter:
            sql += " AND lower(coalesce(p.category, '')) LIKE ?"
            params.append(f"%{category_filter.lower()}%")
        sql += " ORDER BY score DESC, p.date_processed DESC"
        if limit > 0:
            sql += " LIMIT ?"
            params.append(limit)
        rows = conn.execute(sql, params).fetchall()
    finally:
        conn.close()

    candidates: list[PaperCandidate] = []
    for pid, title, score, cat, summary_path, db_doi, db_arxiv, db_pmcid, db_pdf, db_source in rows:
        norm = normalize_title(title)
        meta = by_norm.get(norm) or by_prefix.get(norm[:50]) or {}

        link_dict = {
            "doi": str(db_doi or "").strip(),
            "arxiv_id": str(db_arxiv or "").strip(),
            "pmcid": str(db_pmcid or "").strip(),
            "pdf_url": str(db_pdf or "").strip(),
        }
        merged = {
            "doi": link_dict["doi"] or str(meta.get("doi") or "").strip(),
            "arxiv_id": link_dict["arxiv_id"] or str(meta.get("arxiv_id") or "").strip(),
            "pmcid": link_dict["pmcid"] or str(meta.get("pmcid") or "").strip(),
            "pdf_url": link_dict["pdf_url"] or str(meta.get("pdf_url") or "").strip(),
        }

        if any(link_dict.values()):
            link_source = str(db_source or "paper_links").strip()
        elif any(merged.values()):
            link_source = "metadata_queue"
        elif str(db_source or "").strip() == "miss":
            link_source = "miss"
        else:
            link_source = "none"

        candidates.append(
            PaperCandidate(
                paper_id=str(pid),
                title=title or "",
                score=int(score),
                category=cat or "Uncategorized",
                summary_path=summary_path or "",
                doi=merged["doi"],
                arxiv_id=merged["arxiv_id"],
                pmcid=merged["pmcid"],
                pdf_url=merged["pdf_url"],
                resolved_url=resolve_pdf_url(merged),
                link_source=link_source,
            )
        )
    return candidates


def download_candidate(
    cand: PaperCandidate,
    out_dir: Path = DEFAULT_OUT_DIR,
    timeout: int = 30,
) -> PaperCandidate:
    cat_folder = safe_filename(cand.category.lower(), max_len=36)
    target_dir = out_dir / cat_folder
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / f"{cand.score:02d}_{safe_filename(cand.title)}.pdf"
    cand.local_path = target_file.relative_to(ROOT).as_posix() if target_file.is_relative_to(ROOT) else str(target_file)

    if target_file.is_file() and target_file.stat().st_size > 1024:
        cand.status = "exists"
        cand.note = "already downloaded"
        return cand

    if not cand.resolved_url:
        cand.status = "manual_needed"
        if cand.doi:
            cand.note = "DOI only (no direct OA PDF URL)"
        elif cand.link_source == "miss":
            cand.note = "not found via arXiv/OpenAlex"
        else:
            cand.note = "no URL in paper_links or papers_metadata.json"
        return cand

    try:
        with requests.get(
            cand.resolved_url,
            headers={"User-Agent": USER_AGENT},
            timeout=timeout,
            allow_redirects=True,
            stream=True,
        ) as resp:
            if resp.status_code != 200:
                cand.status = "manual_needed"
                cand.note = f"HTTP {resp.status_code}"
                return cand

            chunks = resp.iter_content(chunk_size=16384)
            first = next(chunks, b"")
            if b"%PDF" not in first[:1024]:
                cand.status = "manual_needed"
                cand.note = "response was not a PDF (likely paywall/HTML challenge)"
                return cand

            with target_file.open("wb") as f:
                f.write(first)
                for chunk in chunks:
                    if chunk:
                        f.write(chunk)

        cand.status = "downloaded"
        cand.note = f"{target_file.stat().st_size // 1024} KB"
        return cand
    except requests.RequestException as exc:
        cand.status = "error"
        cand.note = str(exc)[:140]
        return cand


def format_summary_ref(summary_path: str, out_dir: Path) -> str:
    if not summary_path:
        return ""
    try:
        rel = os.path.relpath((ROOT / summary_path).resolve(), out_dir.resolve()).replace("\\", "/")
    except ValueError:
        rel = summary_path.replace("\\", "/")
    return f" — [summary]({rel})"


def write_reports(candidates: list[PaperCandidate], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "manifest.json").write_text(
        json.dumps([asdict(c) for c in candidates], indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    manual = [c for c in candidates if c.status in ("manual_needed", "error")]
    lines = ["# Manual PDF Queue", ""]
    for c in manual:
        link = format_doi_url(c.doi) or c.resolved_url or "no URL"
        summary_ref = format_summary_ref(c.summary_path, out_dir)
        lines.append(f"- **[{c.score}/10]** {c.title} — {c.note} — {link}{summary_ref}")
    (out_dir / "manual_queue.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Download top-ranked paper PDFs using paper_links and papers_metadata.json.")
    parser.add_argument("--min-score", type=int, default=7)
    parser.add_argument("--limit", type=int, default=25, help="0 = no cap")
    parser.add_argument("--category", type=str, default="", help="Optional substring filter on category")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument("--delay", type=float, default=1.0)
    parser.add_argument("--include-unrescored", action="store_true", help="Also include rows lacking a paper_grades entry")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    candidates = get_ranked_candidates(
        min_score=args.min_score,
        limit=args.limit,
        category_filter=args.category,
        include_unrescored=args.include_unrescored,
    )
    print(f"Matched {len(candidates)} papers (score >= {args.min_score}).")

    if args.dry_run:
        for c in candidates:
            src = c.resolved_url or (f"DOI:{c.doi}" if c.doi else "NO_URL")
            print(f"  [{c.score:2d}] {c.category[:20]:20s} | {c.link_source[:10]:10s} | {c.title[:44]:44s} | {src}")
        return

    for idx, cand in enumerate(candidates, start=1):
        download_candidate(cand, out_dir=args.out)
        print(f"  [{idx}/{len(candidates)}] {cand.status:13s} | [{cand.score:2d}] {cand.title[:48]} ({cand.note})")
        if cand.status in ("downloaded", "manual_needed", "error") and args.delay > 0:
            time.sleep(args.delay)

    write_reports(candidates, args.out)
    counts = {s: sum(1 for c in candidates if c.status == s) for s in ("downloaded", "exists", "manual_needed", "error")}
    print(f"\n[DONE] {counts} | queue: {args.out / 'manual_queue.md'}")


if __name__ == "__main__":
    main()