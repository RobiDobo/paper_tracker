from __future__ import annotations

import argparse
import json
import re
import sqlite3
import time
from pathlib import Path

from grading.llm_grader import call_llm
from grading.prefilter import prefilter
from grading.scorer import compute_final_score

BASE_DIR = Path(__file__).resolve().parent.parent
DB_NAME = str(BASE_DIR / "papers.db")
SUMMARIES_DIR = BASE_DIR / "summaries"
GOLD_PATH = BASE_DIR / "gold_set.json"
PREFILTER_TEXT_CHARS = 1800  # Avoid false drops from tangential mentions late in a summary.


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def build_summary_index(summaries_dir: Path) -> tuple[dict[str, Path], dict[str, Path]]:
    by_name: dict[str, Path] = {}
    by_slug: dict[str, Path] = {}
    if not summaries_dir.exists():
        return by_name, by_slug
    for path in summaries_dir.rglob("*.md"):
        by_name[path.name.lower()] = path
        stem = path.stem.lower()
        if stem.startswith("summary_"):
            stem = stem[len("summary_") :]
        by_slug[slugify(stem)] = path
    return by_name, by_slug


def load_paper_text(
    summary_path: str | None,
    title: str,
    by_name: dict[str, Path],
    by_slug: dict[str, Path],
) -> tuple[str, str]:
    candidates: list[Path] = []
    if summary_path:
        raw = Path(summary_path)
        candidates.extend([raw, BASE_DIR / raw, SUMMARIES_DIR / raw])
        hit = by_name.get(raw.name.lower())
        if hit:
            candidates.append(hit)

    for path in candidates:
        if path.is_file():
            return path.read_text(encoding="utf-8", errors="replace").strip(), path.name

    title_slug = slugify(title)
    if title_slug in by_slug:
        path = by_slug[title_slug]
        return path.read_text(encoding="utf-8", errors="replace").strip(), path.name

    prefix = title_slug[:40]
    if prefix:
        for slug, path in by_slug.items():
            if slug.startswith(prefix) or prefix.startswith(slug[:40]):
                if len(slug) >= 15:
                    return path.read_text(encoding="utf-8", errors="replace").strip(), path.name

    return "", "MISSING_MD"


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate prefilter + LLM rubric on gold_set.json")
    parser.add_argument("--dry-run", action="store_true", help="Check DB matches, .md lookup, and prefilter only")
    parser.add_argument("--delay", type=float, default=1.0, help="Seconds to sleep between LLM calls")
    parser.add_argument("--gold", type=Path, default=GOLD_PATH, help="Path to gold_set.json")
    args = parser.parse_args()

    gold = json.loads(args.gold.read_text(encoding="utf-8"))
    by_name, by_slug = build_summary_index(SUMMARIES_DIR)

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    passed = missing = no_md = llm_calls = 0
    try:
        for item in gold:
            row = conn.execute(
                """
                SELECT id, title, category, summary_path
                FROM processed_papers
                WHERE lower(title) LIKE ?
                LIMIT 1
                """,
                (f"%{item['match'].lower()}%",),
            ).fetchone()

            if not row:
                print(f"[MISS] '{item['match']}'")
                missing += 1
                continue

            title = row["title"] or ""
            category = row["category"] or ""
            paper_text, md_src = load_paper_text(row["summary_path"], title, by_name, by_slug)
            if not paper_text:
                no_md += 1

            action, reason = prefilter(title, paper_text[:PREFILTER_TEXT_CHARS], category)

            if args.dry_run:
                print(f"[DRY ] {action:16s} ({reason:18s}) | md={md_src[:32]:32s} | {title[:55]}")
                continue

            if action == "drop":
                score, flags = 0, [f"dropped:{reason}"]
                detail = "prefilter"
                why = reason
            else:
                if llm_calls > 0 and args.delay > 0:
                    time.sleep(args.delay)
                payload = call_llm(title, paper_text, category)
                llm_calls += 1
                score, flags = compute_final_score(payload, prefilter_action=action)
                detail = (
                    f"{payload.get('exposimetry_rx_match', 0)}+"
                    f"{payload.get('arch_transferability', 0)}+"
                    f"{payload.get('calibration_validation', 0)}+"
                    f"{payload.get('usability_novelty', 0)} "
                    f"[{payload.get('_model', '?')}]"
                )
                why = payload.get("rationale", "")

            ok = item["min"] <= score <= item["max"]
            passed += int(ok)
            tag = "PASS" if ok else "FAIL"
            md_warn = " [no-md]" if not paper_text else ""
            print(
                f"[{tag}] {score:2d} (want {item['min']}-{item['max']}) | "
                f"{item['group']:8s} | {detail:34s} | {title[:48]}{md_warn}"
            )
            if not ok or flags:
                print(f"       flags={flags} | why={why}")
    finally:
        conn.close()

    checked = len(gold) - missing
    if args.dry_run:
        print(f"\nDry run done: matched {checked}/{len(gold)} | missing .md: {no_md}")
    else:
        print(f"\nPassed {passed}/{checked} | missing DB: {missing} | missing .md: {no_md} | LLM calls: {llm_calls}")


if __name__ == "__main__":
    main()