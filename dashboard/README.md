# Causal Impact Engine — Dashboard

An interactive Streamlit dashboard for exploring the Ayushman Bharat (PM-JAY)
causal impact analysis. Lets a user pick an outcome and see, in order:
the naive (misleading) comparison, the proper Difference-in-Differences
estimate, and the robustness checks that stress-test it.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
Then open the local URL Streamlit prints (usually http://localhost:8501).

## What it shows, and why it's structured this way
The dashboard deliberately walks the user through the same journey as the
written analysis — naive comparison first, then the real method, then the
checks that reveal fragility — rather than just showing a single "answer."
This mirrors the actual analytical process and is more honest than a
dashboard that only shows the headline number.

1. **Naive comparison** — raw before/after bars, with a clear warning that
   this number alone is not a valid causal estimate.
2. **DiD estimate** — the proper regression-based estimate, with confidence
   interval and p-value, clustered by state.
3. **Robustness checks** — leave-one-control-state-out table/chart, and a
   permutation test with its own null-distribution histogram. These are
   computed live in the browser (not hardcoded), so a user can pick any of
   the three outcomes and get correct, freshly-computed robustness results
   for that specific outcome — not just the one outcome (insurance coverage)
   that was manually checked in Phase 5's written report.

## Files
- `app.py` — the Streamlit application
- `did_utils.py` — shared DiD/naive/leave-one-out/permutation-test functions,
  written once and reused by both this dashboard and the Phase 4/5 analysis
  scripts, so results are guaranteed to be consistent
- `data/processed/analysis_ready_dataset.csv` — the analysis-ready dataset
- `requirements.txt`

## Verified working
The app was launched locally and confirmed to serve successfully (HTTP 200)
before being included in this deliverable, and its computed values were
cross-checked against the Phase 4/5 written results to confirm they match
exactly.
