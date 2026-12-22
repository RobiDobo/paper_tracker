import argparse
import re
import shutil
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

from db.db_manager import DB_NAME

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
SUMMARIES_DIR = ROOT / "summaries"
INDEX_PATH = ROOT / "INDEX.md"

CATEGORY_FOLDERS = {
    "RF Dosimetry & Exposure": "01_rf_dosimetry_exposure",
    "Probes, Calibration & Phantoms": "02_probes_calibration_phantoms",
    "Antennas & Wearables": "03_antennas_wearables",
    "Receivers, SDR & Detectors": "04_receivers_sdr_detectors",
    "Low-Power Sensors & Harvesting": "05_low_power_sensors_harvesting",
    "General RF & Wireless": "06_general_rf_wireless",
    "Unrelated / Noise": "07_unrelated_noise",
}

COLLAPSED_CATEGORIES = {"General RF & Wireless", "Unrelated / Noise"}


def clean_cell(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "")).replace("|", "\\|").strip()


def md_link(title: str, rel_path: str | None) -> str:
    safe_title = clean_cell(title)
    if not rel_path:
        return safe_title
    return f"[{safe_title}]({quote(rel_path, safe='/')})"


def organize_files(conn: sqlite3.Connection) -> tuple[int, int, int]:
    rows = conn.execute(
        """
        SELECT id, category, summary_path
        FROM processed_papers
        WHERE category IS NOT NULL AND summary_path IS NOT NULL
        """
    ).fetchall()

    # Build quick lookup by filename in case a file was moved manually
    name_lookup = {p.name: p for p in SUMMARIES_DIR.rglob("summary_*.md")} if SUMMARIES_DIR.exists() else {}

    moved = 0
    healed = 0
    missing = 0

    for paper_id, category, rel_path in rows:
        folder = CATEGORY_FOLDERS.get(category)
        if not folder:
            continue

        src = ROOT / rel_path
        if not src.exists():
            alt = name_lookup.get(Path(rel_path).name)
            if alt and alt.exists():
                src = alt
                healed += 1
            else:
                missing += 1
                continue

        dst_dir = SUMMARIES_DIR / folder
        dst_dir.mkdir(parents=True, exist_ok=True)
        dst = dst_dir / src.name

        if src.resolve() != dst.resolve():
            if dst.exists():
                print(f"[WARN] Target already exists, skipping move: {dst.relative_to(ROOT).as_posix()}")
                continue
            shutil.move(str(src), str(dst))
            moved += 1
            final_rel = dst.relative_to(ROOT).as_posix()
        else:
            final_rel = src.relative_to(ROOT).as_posix()

        if final_rel != rel_path:
            conn.execute(
                "UPDATE processed_papers SET summary_path = ? WHERE id = ?",
                (final_rel, paper_id),
            )

    conn.commit()
    return moved, healed, missing


def write_index(conn: sqlite3.Connection):
    rows = conn.execute(
        """
        SELECT title, category, relevance_score, relevance_reason, summary_path, date_processed
        FROM processed_papers
        WHERE relevance_score IS NOT NULL
        ORDER BY relevance_score DESC, date_processed DESC
        """
    ).fetchall()

    cat_counts = Counter(r[1] for r in rows)
    by_cat: dict[str, list[tuple]] = defaultdict(list)
    for r in rows:
        by_cat[r[1]].append(r)

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    top = [r for r in rows if r[2] >= 7]

    high = sum(1 for r in rows if r[2] >= 9)
    useful = sum(1 for r in rows if 7 <= r[2] <= 8)
    support = sum(1 for r in rows if 5 <= r[2] <= 6)
    low = sum(1 for r in rows if r[2] <= 4)

    lines = [
        "# Paper Tracker Index",
        "",
        f"Updated: `{now}` | Scored summaries: **{len(rows)}** | "
        f"9-10: **{high}** | 7-8: **{useful}** | 5-6: **{support}** | 1-4: **{low}**",
        "",
        "## Category Breakdown",
        "",
        "| Category | Count | Folder |",
        "|---|---|---|",
    ]
    for cat, folder in CATEGORY_FOLDERS.items():
        lines.append(f"| {cat} | {cat_counts.get(cat, 0)} | `summaries/{folder}/` |")

    lines.extend([
        "",
        f"## Top Matches — Score 7-10 ({len(top)})",
        "",
    ])
    if top:
        lines.append("| Score | Category | Paper | Why |")
        lines.append("|---|---|---|---|")
        for title, cat, score, reason, path, _ in top:
            lines.append(f"| **{score}/10** | {clean_cell(cat)} | {md_link(title, path)} | {clean_cell(reason)} |")
    else:
        lines.append("_No papers scored 7-10 yet._")

    lines.extend(["", "## By Category", ""])
    ordered_cats = list(CATEGORY_FOLDERS.keys()) + sorted(
        c for c in by_cat if c not in CATEGORY_FOLDERS
    )
    for cat in ordered_cats:
        items = by_cat.get(cat, [])
        if not items:
            continue

        collapse = cat in COLLAPSED_CATEGORIES
        if collapse:
            lines.append(f"<details><summary><strong>{cat} ({len(items)})</strong></summary>\n")
        else:
            lines.append(f"### {cat} ({len(items)})\n")

        lines.append("| Score | Paper | Date | Why |")
        lines.append("|---|---|---|---|")
        for title, _, score, reason, path, date_proc in items:
            day = str(date_proc or "")[:10]
            lines.append(f"| {score}/10 | {md_link(title, path)} | {day} | {clean_cell(reason)} |")

        if collapse:
            lines.append("\n</details>")
        lines.append("")

    INDEX_PATH.write_text("\n".join(lines), encoding="utf-8")
    return len(rows), len(top)


def main():
    parser = argparse.ArgumentParser(description="Organize summaries into category folders and build INDEX.md.")
    parser.add_argument("--organize", action="store_true", help="Move summaries/*.md into numbered category subfolders.")
    args = parser.parse_args()

    conn = sqlite3.connect(DB_NAME)
    try:
        if args.organize:
            moved, healed, missing = organize_files(conn)
            print(f"[OK] Organized files -> moved: {moved}, healed paths: {healed}, missing: {missing}")

        total, top = write_index(conn)
        print(f"[OK] Wrote {INDEX_PATH.name} ({total} scored papers, {top} top matches).")
    finally:
        conn.close()


if __name__ == "__main__":
    main()