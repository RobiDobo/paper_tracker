# Paper Tracker — 3-Layer Grading Pipeline

A low-noise, repeatable grading pipeline that evaluates research papers for a **frequency-selective personal RF dosimeter** dissertation (receive-only ambient EMF exposure logging with an RF switch, SDR front-end, and MCU logger).

It separates cheap deterministic filtering, structured LLM judgment, and Python score caps so keyword collisions (e.g., `SAR`, `ICNIRP`, `phantom`, `Rydberg`, `MRI`) stop drowning out genuinely useful papers.

---

## Architecture Overview

Every paper flows through three chained stages:

```text
Title + Summary (.md) + Category
        │
        ▼
[Layer A: prefilter.py] ─── drop (0 tokens) ──► score = 0, logged reason
        │
        │ pass / flag_quantum_ref
        ▼
[Layer B: llm_grader.py] ──► JSON: rationale + bucket + 4 sub-scores + boolean flags
        │
        ▼
[Layer C: scorer.py] ──────► sum(sub-scores) clamped to min(raw, 10, flag_caps)
```

| File | Responsibility |
| :--- | :--- |
| `prefilter.py` | Zero-token regex gate. Checks `SAFE_OVERRIDE` first (never drop core hits), separates `QUANTUM_KEEP_REF` surveys from ordinary Rydberg papers, and drops unambiguous out-of-scope domains via `HARD_DROP_PATTERNS`. |
| `llm_grader.py` | OpenAI-SDK wrapper (`GEMINI_API_KEY` → `gemini-3.5-flash-lite` / `gemini-3.1-flash-lite`, fallback `OPENROUTER_API_KEY` → `openrouter/free`). Prompts the LLM for a short `rationale`, 4 orthogonal sub-scores, and literal boolean red-flag tags. Never asks for a combined `1–10` score. |
| `scorer.py` | Pure Python math. Clamps sub-scores to their rubric bounds, sums them, enforces hard ceilings via `FLAG_CAPS`, and caps pre-flagged quantum references at `4`. |
| `gold_set.json` | 31-paper regression benchmark split into four roles: `fp` (must drop to `0`), `boundary` (adjacent/capped low), `gem` (indirect hardware/calibration hits), and `tier1` (direct matches). |
| `eval_gold.py` | Read-only test runner against `papers.db` and `summaries/*.md`. Supports `--dry-run` to inspect DB matching, `.md` resolution, and pre-filter drops before spending API calls. |

---

## Quick Start

### 1. Environment variables
Set at least one API key (in your shell or `.env`):
```bash
GEMINI_API_KEY=your_key_here
# Optional fallback:
OPENROUTER_API_KEY=your_key_here
# Optional model overrides:
GEMINI_MODEL=gemini-3.5-flash-lite
OPENROUTER_MODEL=openrouter/free
```

### 2. Verify DB & pre-filter (zero tokens)
```bash
python eval_gold.py --dry-run
```
Confirm that gold-set entries match rows in `processed_papers`, resolve `.md` summaries, and drop known false positives (`mri_coil`, `implant_endoscope`, `medical_imaging`, `wpt_ev`, `comms_beamforming`, `quantum_rydberg`).

### 3. Run the live regression test
```bash
python eval_gold.py --delay 1.5
```
Adjust `--delay` if you hit rate limits (`429`). A healthy benchmark passes ~85–90%+ with all `fp` rows at `0` and strong separation between `boundary` (`0–4`) and `gem`/`tier1` (`6–10`).

---

## Current Scoring Rubric

Sub-scores sum up to **12** before being clamped at **10** in `scorer.py`. This intentional headroom lets a strong hardware/SDR paper (`0` on dosimetry) or calibration paper still reach `6–8`.

| Sub-score | Max | What it rewards |
| :--- | :---: | :--- |
| `exposimetry_rx_match` | `4` | Ambient/personal RF exposure logging, survey protocols against ICNIRP/IEEE, spatial EMF mapping, or measurement-system validation. |
| `arch_transferability` | `4` | Portable SDR/RF-switch/spectrum-sensing hardware, PSD/weak-signal DSP, low-power envelope/wake-up Rx, or broadband/quasi-isotropic probe antennas. |
| `calibration_validation` | `3` | Non-anechoic multipath cleanup, VNA/probe uncertainty budgets, GP validation, body-shadowing characterization, or empirical field/phantom error metrics. |
| `usability_novelty` | `1` | Open/low-cost hardware, reproducible sweep configs, concrete error budgets, or citable benchmark surveys. |

### Hard Caps (`FLAG_CAPS` in `scorer.py`)
* **Capped at `2`:** `is_mri_or_coil`, `is_implant_or_inbody`, `is_medical_imaging`, `is_wpt_ev`, `is_pure_comms_beamforming`
* **Capped at `4`:** `is_rydberg_quantum`, `is_tx_sar_reduction_only`, `prefilter_quantum_ref`

---

## How to Tweak Without Breaking Things

* **An obvious off-topic paper slipped into your top tier:**
  Add **one** narrow regex rule to `HARD_DROP_PATTERNS` in `prefilter.py` (for example, particle-accelerator `LLRF` / `linear accelerator` terms). Do not rewrite `SYSTEM_PROMPT` just to fix one domain collision.
* **A good paper was wrongly dropped at `0`:**
  Check the printed `dropped:<reason>` tag from `eval_gold.py --dry-run`. Add a protective phrase to `SAFE_OVERRIDE` in `prefilter.py` (it always runs before `HARD_DROP_PATTERNS`).
* **A boundary topic scores too high or too low:**
  Adjust its ceiling in `FLAG_CAPS` inside `scorer.py`—no prompt edits or extra LLM calls needed for cap changes.
* **An indirect gem consistently scores slightly low:**
  Read the `why=` rationale printed by `eval_gold.py` and clarify the matching sub-score level in `SYSTEM_PROMPT` (`llm_grader.py`). Always re-run `python eval_gold.py --delay 1.5` after editing the prompt.

### 5 Rules to Remember
1. **Filter cheap, judge expensive** — and always keep a `SAFE_OVERRIDE` escape hatch.
2. **Use orthogonal axes, not a single 1–10 prompt** — and let the maxima sum slightly above 10 (`4+4+3+1 = 12`).
3. **Put `rationale` first in the JSON** — LLMs generate left-to-right; explaining first reduces snap keyword scoring.
4. **Enforce hard caps in Python, not prose** — instruct the LLM to score on merit and let `scorer.py` clamp flagged papers.
5. **Freeze once it works** — if `eval_gold.py` passes cleanly and your top ~25–30 re-scored titles look solid, stop tuning and read the papers.

---

## Reusing This Pipeline for a Different Field

To adapt this tracker to a completely different research topic:

1. **Keep as-is:** the API client/retry/JSON parser in `llm_grader.py` and the runner logic in `eval_gold.py` (only change SQL column names if your DB schema differs).
2. **Rewrite `prefilter.py`:** replace `SAFE_OVERRIDE` with must-keep core phrases for the new topic, and `HARD_DROP_PATTERNS` with that field's common buzzword collisions.
3. **Edit the domain block in `llm_grader.py`:** replace `SYSTEM_PROMPT` (3–4 independent axes + bucket names) and update the boolean flags in `USER_TEMPLATE` and `EXPECTED_FLAGS`.
4. **Update `scorer.py`:** match the axis maxima in `compute_final_score` and map the new flag names to ceilings in `FLAG_CAPS`.
5. **Build a fresh `gold_set.json`:** pick ~25–30 real rows spanning `fp`, `boundary`, `gem`, and `tier1`, run `eval_gold.py`, fix any clear bugs, and stop once it hits ~85–90%+.