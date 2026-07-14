# Phase 1 Summary — Data Acquisition

## Data Source
NFHS-4 (2015-16) and NFHS-5 (2019-21) district-level data, sourced from a public
GitHub repository ([SaiSiddhardhaKalla/NFHS](https://github.com/SaiSiddhardhaKalla/NFHS))
that has already converted the official IIPS PDF fact sheets into clean CSVs and
matched every district to its 2011 Census code across both survey rounds.

Original source: Ministry of Health and Family Welfare / International Institute
for Population Sciences (IIPS), via rchiips.org/nfhs.

## Outcome Variables Selected
| Variable | Column names | Why chosen |
|---|---|---|
| **Institutional births (%)** | `inst_births_nfhs4`, `inst_births_nfhs5` | Primary outcome — hospital-based childbirth is a direct, well-measured indicator of healthcare access |
| Health insurance/financing scheme coverage (%) | `insurance_coverage_nfhs4`, `insurance_coverage_nfhs5` | Secondary outcome — most direct proxy for PM-JAY's stated goal |
| Average out-of-pocket delivery expenditure (Rs) | `oop_expenditure_nfhs4`, `oop_expenditure_nfhs5` | Secondary outcome — tests the scheme's core financial-protection claim |

## Final Dataset: `analysis_ready_dataset.csv`
- **642 districts** across 34 states/UTs
- **572 treatment districts** (adopted PM-JAY in 2018)
- **59 control districts** (Odisha, NCT of Delhi, West Bengal — zero PM-JAY exposure through the NFHS-5 window)
- **11 excluded districts** (Telangana — ambiguous adoption timing, held out for a separate robustness check)
- **Zero missing values** across all three outcome variables — no imputation needed

## Columns
`State, District, DISTRICT, DT_CEN_CD, Group, PMJAY_Adoption_Year, oop_expenditure_nfhs4, insurance_coverage_nfhs4, inst_births_nfhs4, oop_expenditure_nfhs5, insurance_coverage_nfhs5, inst_births_nfhs5`

## Known Data Quality Notes (carry into Phase 2)
- A small number of "Chhattisgarh" rows had a trailing space in the state name in
  the raw file — already stripped during processing, but worth a spot-check.
- 65 districts formed after the 2011 Census (per the source repo's README) lack
  a Census code and may need manual handling if they appear in your final sample.
- District name spelling can differ slightly between the two data files (e.g.
  "Baleshwar" vs "Balasore") — this repo already resolved most of these, but
  worth a visual sanity check before Phase 2 cleaning.

## Files Produced
- `data/lookup/state_treatment_status.csv` — state-level treatment/control/excluded classification with adoption year and notes
- `data/processed/analysis_ready_dataset.csv` — final merged, wide-format, district-level dataset ready for Phase 2 (cleaning/EDA) and Phase 3 (naive analysis)

## Next: Phase 2 (Data Cleaning & Merging)
Since this data is already merged and remarkably clean, Phase 2 will be lighter
than originally planned — mainly:
- [ ] Spot-check district name matches against known naming inconsistencies
- [ ] Decide how to handle the 65 post-2011 districts if any fall in treatment/control groups
- [ ] Compute simple derived columns (e.g. raw change = NFHS5 - NFHS4) to set up for Phase 3
