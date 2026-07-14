# Phase 2 Summary — Data Cleaning & Merging

## What Was Checked
1. **Duplicate districts** — Found one real data-entry bug in the source: a row
   for "Saraikela-Kharsawan" (Jharkhand) was mislabeled as "Sahibganj" in the
   `District` display column (its internal `DISTRICT` identifier correctly said
   `Saraikela-kharsawan_24`). **Fixed** by relabeling and correcting the Census
   code. Zero duplicates remain.
2. **Out-of-range values** — Checked all percentage columns for values outside
   0-100%, and expenditure columns for negative values. **None found.**
3. **Missing post-2011 districts** — 65 districts formed after the 2011 Census
   lack Census codes in the source data (per its README) and were silently
   dropped during the earlier merge (707 → 642 districts). Checked whether any
   fall inside our treatment/control states:
   - **Odisha:** 0 missing
   - **West Bengal:** 0 missing
   - **NCT of Delhi:** 2 missing (Shahdara, South East) — Delhi still has 9 of
     11 districts represented, not a material gap
   - **Telangana:** 19 missing — irrelevant, since Telangana is already excluded
     from the main analysis
4. **Data quality red flag confirmed** — Telangana's average NFHS-4 institutional
   births value came back as 0.00, clearly bad/placeholder data (the source
   repo's own changelog flags "Telangana NFHS-4 details" as a known past issue).
   This independently confirms Phase 0's decision to exclude Telangana from the
   main analysis was the right call.

## What Was Added
Three derived "change" columns, computed as NFHS-5 minus NFHS-4, to set up
Phase 3's naive before/after comparison:
- `change_inst_births`
- `change_insurance_coverage`
- `change_oop_expenditure`

## Quick Sanity Check (raw averages, not yet causal)
| Group | Avg. institutional births change | Avg. insurance coverage change |
|---|---|---|
| Treatment (572 districts) | (see dataset) | +16.90 points |
| Control (59 districts) | (see dataset) | +2.44 points |

This raw gap is exactly what Phase 3 will examine — and exactly why it's not
yet a valid causal claim. Treatment and control states may have differed in
other ways too (this is the "naive comparison" trap the project is built to
demonstrate and then correct for).

## Final Dataset
`data/processed/analysis_ready_dataset.csv` — 642 districts, 15 columns, zero
missing values, zero duplicates. Ready for Phase 3.

## Next: Phase 3 (Naive Analysis)
- [ ] Plot raw before/after trends for treatment vs control
- [ ] Write up the naive conclusion someone might wrongly draw from this alone
- [ ] Set up the transition into the proper DiD estimation (Phase 4)
