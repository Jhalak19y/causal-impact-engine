# Phase 0 Research Notes — Causal Impact of Ayushman Bharat (PM-JAY)

## The Question
Did Ayushman Bharat (PM-JAY) cause a real improvement in health outcomes, beyond
what would have happened anyway due to general national trends?

## Why This Scheme Works Well for a Causal Study
Ayushman Bharat was **not** adopted by all states at the same time. This staggered,
multi-year rollout gives a natural "treatment vs control" split — exactly what a
Difference-in-Differences (DiD) design needs.

## State Rollout Timeline (verified July 2026)

| State/UT | Adoption Status | Notes |
|---|---|---|
| Most states (~30) | Joined at national launch, September 2018 | Immediate adopters — core "treatment" group |
| Kerala | Joined November 2019 | Had its own scheme, joined anyway |
| Telangana | Opted out at launch, rejoined May 2021 | Borderline case — exclude or treat carefully |
| Odisha | Held out until January 2025 | Ran its own scheme, Biju Swasthya Kalyana Yojana (BSKY) |
| Delhi | Held out until April 2025 | Political non-adoption for years |
| West Bengal | Held out until June 2026 | Very recent — joined after 2026 state election |

## The Key Insight for Your Design
Your two survey windows are:
- **NFHS-4**: 2015-16 (before the scheme existed — this is your "before" snapshot for everyone)
- **NFHS-5**: 2019-21 (this is your "after" snapshot)

By the NFHS-5 survey window (2019-21):
- **Treatment group** (2018 adopters) had already had ~2-3 years of exposure to the scheme.
- **Control group** — Odisha, Delhi, West Bengal — had **zero exposure**. They hadn't joined yet.
- Telangana is a borderline case (rejoined May 2021, right at the edge of the NFHS-5 window) — likely best to exclude it from the main analysis, or run it as a robustness check.

This means the NFHS-4 → NFHS-5 window gives a genuinely clean comparison:
some states got several years of treatment, others got none, and the survey
timing lines up well with that split.

## Honest Caveat (important — flag this, don't hide it)
Odisha and West Bengal are not a "no healthcare policy" control group — they had
**their own state-run health insurance schemes** running the whole time
(e.g., Odisha's BSKY). So the comparison is really:
> "PM-JAY vs. a state's own alternative scheme"

...not "PM-JAY vs. nothing." This needs to be stated clearly in the final write-up.
It doesn't break the analysis — it just means the honest conclusion is framed as
"PM-JAY's incremental effect over state-run alternatives," not "the effect of having
any health coverage at all." This kind of caveat is exactly what makes a project
look rigorous rather than naive.

## Proposed Treatment / Control Groups for the Analysis

**Treatment group:** States that adopted PM-JAY in September 2018 (the bulk of India)

**Control group:** Odisha, Delhi, West Bengal (zero PM-JAY exposure through NFHS-5 window)

**Excluded / handled separately:** Telangana (ambiguous timing), Kerala (adopted late
but still well before NFHS-5 — could go in main treatment group, worth a robustness check)

## Candidate Outcome Variables (from NFHS-4 / NFHS-5, district-level)
1. % institutional deliveries (childbirth in a hospital/health facility, not home)
2. % households with any member covered by health insurance/scheme
3. Out-of-pocket health expenditure indicators (if available at district level)

Pick 1 as the primary outcome for the main analysis, keep the other 2 as secondary/
robustness outcomes — don't try to analyze all three with equal depth.

## What's Next: Phase 1 (Data Acquisition)
- [ ] Download NFHS-4 and NFHS-5 district-level fact sheets
- [ ] Confirm which of the 3 candidate outcome variables are actually available
      at district level in both surveys (not just state level)
- [ ] Build the state → treatment/control lookup table as a clean CSV
- [ ] Note any district name/boundary mismatches between NFHS-4 and NFHS-5 to handle in Phase 2

## Sources
- Wikipedia: Ayushman Bharat Yojana (rollout history, state-by-state)
- News on Air: Odisha becomes 34th State/UT to implement PM-JAY (Jan 2025)
- ClearTax: Ayushman Card overview (confirms full pan-India rollout as of June 2026)
- Business Standard (2020): early record of the 4 holdout states
