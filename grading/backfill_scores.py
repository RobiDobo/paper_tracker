from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

from db.db_manager import DB_NAME, init_db
from grading.llm_grader import call_llm
from grading.prefilter import prefilter
from grading.scorer import compute_final_score

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
SUMMARIES_DIR = ROOT / "summaries"
load_dotenv(ROOT / ".env")

GRADER_VERSION = 2
MAX_BODY_CHARS = 6000        # Matches eval_gold.py context length
PREFILTER_TEXT_CHARS = 1800  # Avoid false drops from late tangential mentions

CATEGORIES = [
    "RF Dosimetry & Exposure",
    "Probes, Calibration & Phantoms",
    "Antennas & Wearables",
    "Receivers, SDR & Detectors",
    "Low-Power Sensors & Harvesting",
    "General RF & Wireless",
    "Unrelated / Noise",
]

# Maps llm_grader.py bucket slugs -> existing CATEGORIES strings used by build_index.py
BUCKET_TO_CATEGORY = {
    "01_rf_dosimetry_exposure": "RF Dosimetry & Exposure",
    "02_probes_calibration_phantoms": "Probes, Calibration & Phantoms",
    "03_antennas_wearables": "Antennas & Wearables",
    "04_receivers_sdr_detectors": "Receivers, SDR & Detectors",
    "05_low_power_sensors_harvesting": "Low-Power Sensors & Harvesting",
    "06_quantum_reference": "General RF & Wireless",
    "unrelated": "Unrelated / Noise",
}

DROP_REASON_CATEGORY = {
    "quantum_rydberg": "Unrelated / Noise",
    "mri_coil": "Unrelated / Noise",
    "implant_endoscope": "Unrelated / Noise",
    "medical_imaging": "Unrelated / Noise",
    "wpt_ev": "Unrelated / Noise",
    "comms_beamforming": "Unrelated / Noise",
    "astro_cosmology": "Unrelated / Noise",
}


def make_safe_title(title: str) -> str:
    """Matches download_and_parse.py sanitizer verbatim."""
    return re.sub(r"[^a-zA-Z0-9_\-]", "_", title or "")[:50]


def slug_from_summary_name(name: str) -> str | None:
    if not name.startswith("summary_"):
        return None
    for suffix in ("_PMC.txt.md", ".pdf.md", ".txt.md"):
        if name.endswith(suffix):
            return name[len("summary_") : -len(suffix)]
    return None


def scan_summaries() -> dict[str, list[Path]]:
    by_slug: dict[str, list[Path]] = defaultdict(list)
    if not SUMMARIES_DIR.exists():
        return by_slug
    for p in sorted(SUMMARIES_DIR.rglob("summary_*.md")):
        slug = slug_from_summary_name(p.name)
        if slug:
            by_slug[slug].append(p)
    for slug in by_slug:
        by_slug[slug].sort(key=lambda x: (0 if x.name.endswith(".pdf.md") else 1, x.name))
    return by_slug


def extract_body(path: Path, max_chars: int = MAX_BODY_CHARS) -> str:
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    lines = text.splitlines()
    if lines and lines[0].lstrip().startswith("# "):
        lines = lines[1:]
    return "\n".join(lines).strip()[:max_chars]


def clean_reason(text: str, max_len: int = 180) -> str:
    s = re.sub(r"\s+", " ", str(text or "")).replace("|", "/").strip()
    return s[:max_len]


def ensure_grades_table(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS paper_grades (
            paper_id TEXT PRIMARY KEY,
            grader_version INTEGER NOT NULL,
            prefilter_action TEXT,
            prefilter_reason TEXT,
            bucket TEXT,
            subscores_json TEXT,
            flags_json TEXT,
            final_score INTEGER,
            model TEXT,
            rationale TEXT,
            graded_at TEXT
        )
        """
    )
    conn.commit()


def load_graded_v2_ids(conn: sqlite3.Connection) -> set[str]:
    rows = conn.execute(
        "SELECT paper_id FROM paper_grades WHERE grader_version >= ?",
        (GRADER_VERSION,),
    ).fetchall()
    return {str(r[0]) for r in rows}


def build_matches(
    conn: sqlite3.Connection,
    rescore: bool = False,
    force: bool = False,
    v2_ids: set[str] | None = None,
):
    v2_ids = v2_ids or set()
    files_by_slug = scan_summaries()
    rows = conn.execute(
        """
        SELECT id, title, status, category, relevance_score, summary_path, date_processed
        FROM processed_papers
        ORDER BY CASE WHEN status = 'YES' THEN 0 ELSE 1 END,
                 date_processed DESC
        """
    ).fetchall()

    rows_by_slug: dict[str, list[tuple]] = defaultdict(list)
    for r in rows:
        rows_by_slug[make_safe_title(r[1])].append(r)

    to_score = []
    already_scored = 0
    empty_files = []
    collisions = []
    unmatched_files = []

    for slug, file_list in files_by_slug.items():
        candidates = rows_by_slug.get(slug, [])
        if not candidates:
            unmatched_files.append(file_list[0].relative_to(ROOT).as_posix())
            continue

        file_rel_set = {f.relative_to(ROOT).as_posix() for f in file_list}
        chosen = next((c for c in candidates if c[5] in file_rel_set), candidates[0])
        if len([c for c in candidates if c[2] == "YES"]) > 1:
            collisions.append((slug, len(candidates), chosen[0]))

        paper_id, title, _, existing_cat, score, existing_path, _ = chosen
        chosen_file = next(
            (f for f in file_list if f.relative_to(ROOT).as_posix() == existing_path),
            file_list[0],
        )
        rel_path = chosen_file.relative_to(ROOT).as_posix()

        pid_str = str(paper_id)
        if not force:
            if rescore and pid_str in v2_ids:
                already_scored += 1
                continue
            if not rescore and (score is not None or pid_str in v2_ids):
                already_scored += 1
                continue

        body = extract_body(chosen_file)
        if len(body) < 120:
            empty_files.append(rel_path)
            continue

        to_score.append((paper_id, title or slug, existing_cat or "", rel_path, body))

    return {
        "total_files": sum(len(v) for v in files_by_slug.values()),
        "to_score": to_score,
        "already_scored": already_scored,
        "empty_files": empty_files,
        "collisions": collisions,
        "unmatched_files": unmatched_files,
    }


def save_grade(
    conn: sqlite3.Connection,
    paper_id,
    rel_path: str,
    category: str,
    score: int,
    reason: str,
    action: str,
    pf_reason: str,
    bucket: str,
    subscores: dict,
    flags: dict,
    model: str,
    rationale: str,
) -> None:
    """Save a grade for a paper."""
    db_score = max(1, min(10, int(score)))
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    conn.execute(
        """
        UPDATE processed_papers
        SET category = ?, relevance_score = ?, relevance_reason = ?, summary_path = ?
        WHERE id = ?
        """,
        (category, db_score, clean_reason(reason), rel_path, paper_id),
    )
    conn.execute(
        """
        INSERT INTO paper_grades (
            paper_id, grader_version, prefilter_action, prefilter_reason,
            bucket, subscores_json, flags_json, final_score, model, rationale, graded_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(paper_id) DO UPDATE SET
            grader_version = excluded.grader_version,
            prefilter_action = excluded.prefilter_action,
            prefilter_reason = excluded.prefilter_reason,
            bucket = excluded.bucket,
            subscores_json = excluded.subscores_json,
            flags_json = excluded.flags_json,
            final_score = excluded.final_score,
            model = excluded.model,
            rationale = excluded.rationale,
            graded_at = excluded.graded_at
        """,
        (
            str(paper_id),
            GRADER_VERSION,
            action,
            pf_reason,
            bucket,
            json.dumps(subscores),
            json.dumps(flags),
            db_score,
            model,
            rationale,
            now,
        ),
    )


def recompute_from_saved(conn: sqlite3.Connection) -> None:
    """Re-apply prefilter.py and scorer.py FLAG_CAPS offline with zero LLM calls."""
    rows = conn.execute(
        """
        SELECT g.paper_id, g.prefilter_action, g.prefilter_reason, g.bucket,
               g.subscores_json, g.flags_json, g.rationale, p.title, p.category, p.summary_path
        FROM paper_grades g
        JOIN processed_papers p ON CAST(p.id AS TEXT) = g.paper_id
        WHERE g.grader_version >= ?
        """,
        (GRADER_VERSION,),
    ).fetchall()

    updated = 0
    for pid, old_action, old_pf_reason, bucket, sub_j, flags_j, rationale, title, cat, rel_path in rows:
        body = ""
        if rel_path:
            fpath = ROOT / rel_path
            if fpath.is_file():
                body = extract_body(fpath, max_chars=PREFILTER_TEXT_CHARS)

        action, pf_reason = prefilter(title or "", body, cat or "")
        if action == "drop":
            score = 0
            new_cat = DROP_REASON_CATEGORY.get(pf_reason, "Unrelated / Noise")
            reason = f"[dropped:{pf_reason}]"
        else:
            subscores = json.loads(sub_j or "{}")
            flags = json.loads(flags_j or "{}")
            if not subscores and old_action == "drop":
                # Previously dropped by prefilter, now un-dropped; clear so next run scores it.
                conn.execute("DELETE FROM paper_grades WHERE paper_id = ?", (str(pid),))
                conn.execute(
                    "UPDATE processed_papers SET relevance_score = NULL WHERE CAST(id AS TEXT) = ?",
                    (str(pid),),
                )
                updated += 1
                continue
            payload = {**subscores, "flags": flags}
            score, triggered = compute_final_score(payload, prefilter_action=action)
            new_cat = BUCKET_TO_CATEGORY.get(bucket or "", cat or "Unrelated / Noise")
            prefix = f"[cap:{','.join(triggered)}] " if triggered else ""
            reason = f"{prefix}{rationale or ''}".strip()
        db_score = max(1, min(10, int(score)))
        conn.execute(
            "UPDATE processed_papers SET category = ?, relevance_score = ?, relevance_reason = ? WHERE CAST(id AS TEXT) = ?",
            (new_cat, db_score, clean_reason(reason), str(pid)),
        )
        conn.execute(
            "UPDATE paper_grades SET prefilter_action = ?, prefilter_reason = ?, final_score = ? WHERE paper_id = ?",
            (action, pf_reason, score, str(pid)),
        )
        updated += 1

    conn.commit()
    print(f"[OK] Recomputed {updated} saved v{GRADER_VERSION} grades offline (0 API calls).")


def main() -> None:
    parser = argparse.ArgumentParser(description="Score paper summaries using prefilter + structured LLM rubric + Python caps.")
    parser.add_argument("--dry-run", action="store_true", help="Check DB matches and prefilter drops without API calls.")
    parser.add_argument("--limit", type=int, default=0, help="Process at most N papers (0 = all).")
    parser.add_argument("--delay", type=float, default=1.5, help="Minimum seconds between LLM calls.")
    parser.add_argument("--commit-every", type=int, default=10, help="Commit SQLite every N processed papers.")
    parser.add_argument("--rescore", action="store_true", help="Upgrade papers not yet graded by v2 (resumable).")
    parser.add_argument("--force", action="store_true", help="Re-grade even papers already at v2.")
    parser.add_argument("--recompute-caps", action="store_true", help="Re-apply prefilter.py and scorer.py caps offline (0 API calls).")
    parser.add_argument("--max-consecutive-errors", type=int, default=5, help="Stop cleanly after N LLM errors in a row.")
    args = parser.parse_args()

    init_db()
    conn = sqlite3.connect(DB_NAME)
    ensure_grades_table(conn)

    try:
        if args.recompute_caps:
            recompute_from_saved(conn)
            return

        v2_ids = load_graded_v2_ids(conn)
        report = build_matches(conn, rescore=args.rescore, force=args.force, v2_ids=v2_ids)
        to_score = report["to_score"]

        print(f"Summary files found : {report['total_files']}")
        print(f"Already scored/v{GRADER_VERSION}  : {report['already_scored']}")
        print(f"Ready to process    : {len(to_score)}")
        print(f"Empty/stub files    : {len(report['empty_files'])}")
        print(f"Prefix collisions   : {len(report['collisions'])}")
        print(f"Unmatched files     : {len(report['unmatched_files'])}")

        if args.limit > 0:
            to_score = to_score[: args.limit]
            print(f"Applying --limit {args.limit}")

        if args.dry_run:
            drop_counts: dict[str, int] = defaultdict(int)
            llm_needed = 0
            for _, title, existing_cat, _, body in to_score:
                action, reason = prefilter(title, body[:PREFILTER_TEXT_CHARS], existing_cat)
                if action == "drop":
                    drop_counts[reason] += 1
                else:
                    llm_needed += 1
            print(f"\n[DRY RUN] Prefilter drops : {sum(drop_counts.values())} {dict(drop_counts)}")
            print(f"[DRY RUN] LLM calls needed: {llm_needed}")
            return

        if not to_score:
            print("[OK] Nothing new to score.")
            return

        dropped = llm_ok = failed = consecutive_errors = 0
        last_llm_ts = 0.0

        for i, (paper_id, title, existing_cat, rel_path, body) in enumerate(to_score, start=1):
            action, pf_reason = prefilter(title, body[:PREFILTER_TEXT_CHARS], existing_cat)

            if action == "drop":
                cat = DROP_REASON_CATEGORY.get(pf_reason, "Unrelated / Noise")
                save_grade(
                    conn, paper_id, rel_path, cat, 0, f"[dropped:{pf_reason}]",
                    action, pf_reason, "unrelated", {}, {}, "prefilter", pf_reason,
                )
                dropped += 1
            else:
                elapsed = time.time() - last_llm_ts
                if last_llm_ts > 0 and elapsed < args.delay:
                    time.sleep(args.delay - elapsed)

                try:
                    payload = call_llm(title, body, existing_cat)
                    last_llm_ts = time.time()
                    consecutive_errors = 0
                except Exception as exc:
                    last_llm_ts = time.time()
                    failed += 1
                    consecutive_errors += 1
                    print(f"  [ERR {i}/{len(to_score)}] {title[:55]} | {str(exc)[:140]}")
                    if consecutive_errors >= args.max_consecutive_errors:
                        conn.commit()
                        print(f"\n[STOP] {consecutive_errors} consecutive LLM errors. Progress saved; re-run later to resume.")
                        break
                    continue

                score, triggered = compute_final_score(payload, prefilter_action=action)
                bucket = payload.get("bucket", "unrelated")
                cat = BUCKET_TO_CATEGORY.get(bucket, "Unrelated / Noise")
                rationale = payload.get("rationale", "")
                prefix = f"[cap:{','.join(triggered)}] " if triggered else ""
                subscores = {
                    "exposimetry_rx_match": payload.get("exposimetry_rx_match", 0),
                    "arch_transferability": payload.get("arch_transferability", 0),
                    "calibration_validation": payload.get("calibration_validation", 0),
                    "usability_novelty": payload.get("usability_novelty", 0),
                }
                flags = payload.get("flags", {})
                model = payload.get("_model", "unknown")

                save_grade(
                    conn, paper_id, rel_path, cat, score, f"{prefix}{rationale}",
                    action, pf_reason, bucket, subscores, flags, model, rationale,
                )
                llm_ok += 1
                print(f"  [{i}/{len(to_score)}] {score:2d} | {cat[:22]:22s} | {title[:52]}")

            if i % args.commit_every == 0:
                conn.commit()

        conn.commit()
        print(f"\n[DONE] Prefilter dropped: {dropped} | LLM scored: {llm_ok} | Failed: {failed}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()