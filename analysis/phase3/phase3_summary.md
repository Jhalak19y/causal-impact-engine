# Phase 3 Summary — Naive Analysis (Before Proper Causal Method)

## Purpose of This Phase
Before running the real causal method (Phase 4), we run the naive, common-sense
comparison — literally just "how much did each group change, and what's the
difference?" This is what most people (and most junior analysts) would do first.
The whole point is to show why this simple approach is misleading, so the
DiD result in Phase 4 lands with real weight.

## Naive Method Used
For each outcome: `(Treatment group's average change) − (Control group's average change)`
This is a "poor man's DiD" — it looks like the real method but skips the
statistical safeguards (standard errors, controls for other differences,
parallel-trends checks) that make DiD trustworthy.

## Results

| Outcome | Treatment change | Control change | Naive "effect" |
|---|---|---|---|
| Institutional births (%) | +15.58 pts | +25.18 pts | **−9.60 pts** |
| Insurance/scheme coverage (%) | +16.90 pts | +2.44 pts | **+14.46 pts** |
| Out-of-pocket delivery expenditure (Rs) | +841.74 | −936.10 | **+Rs 1,777.84** |

## The Naive (Wrong) Conclusion Someone Might Draw
"Ayushman Bharat states saw insurance coverage rise sharply — the scheme is clearly
working on that front. But institutional births actually grew *faster* in the
non-adopting states, and out-of-pocket costs went *up* in PM-JAY states while
*falling* in non-adopting states. So maybe PM-JAY increased insurance paperwork
without improving real outcomes, and even made healthcare more expensive?"

**This conclusion is exactly the kind of thing a naive analysis produces — a mix
of results that don't tell a coherent story, and could easily be reported as
"the scheme partially backfired."**

## Why This Naive Conclusion Is Likely Wrong (the real insight of this phase)
Look at the **starting points** (NFHS-4, before PM-JAY existed anywhere):

| Outcome | Treatment (2015-16) | Control (2015-16) |
|---|---|---|
| Institutional births | 72.70% | 66.94% |
| Insurance coverage | 21.71% | 35.76% |
| OOP expenditure | Rs 2,652 | Rs 4,357 |

The two groups did **not** start from the same place. Control states already had
**higher** insurance coverage and **higher** out-of-pocket costs *before* PM-JAY
existed anywhere — almost certainly because Odisha and West Bengal already ran
their own state health schemes (as flagged back in Phase 0). Institutional births
in control states also had more room to catch up (lower starting point).

This is the textbook problem the naive method can't see: **if the two groups were
already on different trajectories before the policy even happened, a simple
before/after subtraction confuses "catching up" or "already different" with
"caused by the policy."** A valid DiD design requires checking that treatment and
control districts were moving in *parallel* before treatment — something we
have not yet verified. That check happens in Phase 5 (robustness checks), and if
it fails, the headline naive numbers above should not be trusted at face value.

## Chart
`naive_comparison_chart.png` — side-by-side before/after bars for institutional
births and insurance coverage, treatment vs control.

## What Phase 4 Needs to Fix
1. Run a proper DiD regression (controls for group-level fixed effects and time trends)
2. Explicitly test the **parallel trends assumption** — do treatment and control
   districts show similar trends in the years *before* adoption? (NFHS data alone
   can't fully test this since we only have 2 time points; this will be flagged
   as a limitation, not hidden)
3. Report confidence intervals, not just point estimates — the naive numbers
   above have no sense of statistical uncertainty attached
4. Consider running Insurance coverage and OOP expenditure as separate models
   given how differently they behaved above

## Files Produced
- `analysis/phase3/naive_analysis.py` — script producing the summary table and chart
- `analysis/phase3/naive_summary_table.csv` — group-level averages
- `analysis/phase3/naive_comparison_chart.png` — visual comparison
