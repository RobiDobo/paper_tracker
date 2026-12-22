# Paper Tracker — Personal RF/EMF Dosimeter

Automated pipeline that finds, filters, grades, summarizes, and resolves links for papers relevant to designing a **frequency-selective personal RF/EMF dosimeter**.

GitHub Actions handles the grinding every 4 hours (`0 */4 * * *` UTC). You just pull and grab what's worth reading.

## Daily Workflow

1. **Pull** the latest changes in GitHub Desktop (`papers.db`, `summaries/`, `INDEX.md`).
2. **Skim [`INDEX.md`](INDEX.md)** to see new high-scoring papers organized into categories (`01_`–`07_`).
3. **Download new top-hit PDFs** (already-downloaded files are skipped automatically):
   ```cmd
   python -m links.fetch_ranked --min-score 7 --limit 0