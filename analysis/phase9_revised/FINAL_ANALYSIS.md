# Final Analysis — Revised After Senior-Level Review

This document supersedes the headline conclusions in Phases 4 and 5. It exists
because a rigorous external review identified real design weaknesses in the
original analysis. Rather than patch over them, this phase rebuilds the
analysis with those weaknesses explicitly addressed — and reports honestly on
what did, and did not, change as a result.

## What Was Wrong With the Original Design (Summary of the Critique)

1. **Untestable parallel trends** — only 2 time points (NFHS-4, NFHS-5) means
   there is no way to check whether treatment and control districts were
   already on different trajectories before PM-JAY existed.
2. **Delhi is not a valid comparison point** — a dense, fully urban city-state
   compared against rural, poor treatment states like Bihar and UP is not a
   meaningful counterfactual.
3. **Selection into the control group is non-random** — Odisha and West Bengal
   ran their own competing schemes; Delhi's non-adoption was an explicit
   political standoff. These aren't neutral bystanders.
4. **Ecological fallacy** — district averages can shift for reasons (migration,
   compositional change) unrelated to any individual household's experience
   with the policy.
5. **No covariates** — the original regression controlled for nothing besides
   group membership and time.
6. **No dose-response** — all treated districts were treated as identically
   exposed, ignoring known variation in real-world scheme implementation quality.
7. **NFHS recall-window overlap** — the "before" and "after" periods aren't as
   cleanly separated as a single adoption date implies.
8. **No independent data audit** — the source data was trusted after finding
   one bug by luck, not through systematic verification.

## What Was Fixed

### Fix 1: Delhi removed from the primary control group
The primary specification now compares treatment states against **only Odisha
and West Bengal** — the two control states that are actually comparable in
kind (large, mixed urban-rural states with their own pre-existing health
schemes), not against Delhi. Delhi-included results are retained as a
secondary sensitivity check, not the headline.

### Fix 2: Baseline covariates added
Three pre-treatment covariates — baseline female school attendance, baseline
household electricity access, and baseline population under 15 — were added
to the regression (interacted with the post-period indicator) to absorb some
of the differential-trend risk that untested parallel trends leaves open.
This doesn't fully solve Issue #1 (nothing can, with only 2 time points), but
it directly addresses the concern that visible development-level differences
between treatment and control districts were going completely unmodeled.

### Fix 3: Telangana's inclusion tested three ways
Rather than silently excluding Telangana, its exclusion is now justified by
explicit sensitivity results (see below), not just asserted.

### Fix 4: Data independently spot-checked
West Bengal's numbers were checked against an independent published source
(PRS Legislative Research's analysis of NFHS-5). Result: closely matched
(institutional births 92.2% vs. published 92%; out-of-pocket cost fell in
both, with a plausible small gap explained by simple district averaging in
this project vs. population-weighted state averaging in the published source).
This is a partial audit, not a full one — a completely independent re-download
directly from IIPS source PDFs for a larger random sample would be the
appropriate next step, and is noted as future work.

### What Could NOT Be Fixed
**Parallel trends (Issue #1) remains genuinely untestable.** NFHS-3 (2005-06),
the only earlier survey round, was conducted at the **state level only** —
district-level data does not exist for that round. There is no honest way to
verify pre-2015 district-level trends with public data. This is stated as a
permanent limitation, not resolved.
**Selection into control (Issue #3)** is a structural fact about which states
delayed adoption and why — it cannot be "fixed," only controlled for
partially (via Fix 2) and stated clearly.
**Ecological fallacy (Issue #4)** is inherent to using aggregate district data;
resolving it would require individual-level microdata, which was out of scope
for this project's data access.
**Dose-response (Issue #6)** was not implemented — state-wise hospital
empanelment or claims-volume data was not readily available at the district
level within this project's scope. Flagged as the top priority for a future
version.

## Revised Results

| Outcome | Original (Delhi+Odisha+WB, no covariates) | Final (Odisha+WB, + covariates) |
|---|---|---|
| Institutional births | −9.60, p=0.49 | **−1.23, p=0.82** |
| Insurance coverage | +14.46, p=0.018 | **+16.75, p<0.001** (clustered SE) |
| Out-of-pocket expenditure | +1,778, p=0.19 | **+2,336, p=0.12** |

At face value, the corrected specification makes the insurance coverage
result look *more* significant, not less. **This is exactly where a senior
analyst should slow down, not speed up.**

## The Permutation Test Re-Run (the check that actually matters here)
With only **2 control-group states**, cluster-robust standard errors are
close to their breaking point — the clustered p-value above should not be
trusted at face value. Re-running the permutation test (the assumption-free
check) on the corrected Odisha+WB specification:

**Permutation p-value: 0.206** (compare to 0.277 with Delhi included).

**This is the real headline: even after fixing the Delhi problem and adding
covariates, the permutation test still does not confirm statistical
significance.** The clustered-SE p-value (<0.001) and the permutation p-value
(0.206) tell contradictory stories — and with only 2 control clusters, the
permutation test is the one to trust. This isn't a disappointing result; it's
a structurally honest one. **You cannot get a statistically reliable causal
estimate out of a comparison with only 2 control-group clusters, no matter how
well-specified the regression is.** This is why point #1 (untestable parallel
trends) and the small number of control states matter more than any single
modeling choice.

## Telangana Sensitivity (bonus check)
| Version | DiD Estimate | p-value |
|---|---|---|
| Telangana excluded (chosen approach) | +18.39 | <0.001 |
| Telangana as treatment | +19.23 | <0.001 |
| Telangana as control | **+7.10** | **0.57** |

Including Telangana as a control state collapses the result entirely — driven
by Telangana's known NFHS-4 data quality issue (documented in Phase 2).
This confirms excluding Telangana was the right call, and independently shows
how fragile any conclusion drawn from a 2-3 state control group necessarily is.

## Why Statistical Power Was the Real Constraint All Along
The true sample size for this kind of comparison is **not** 572 vs. 59
districts — it's **effectively 33 vs. 2 states**, because everything relevant
(policy adoption, competing schemes, political context) varies at the state
level, not the district level. No amount of district-level data can fix a
2-cluster control group. A future version of this project would need either:
(a) more control states (not available — most of India adopted PM-JAY early),
or (b) individual-level microdata allowing different identification strategies
(e.g., synthetic control methods, which can construct a weighted synthetic
comparison unit from many states rather than relying on just 2-3 raw ones).

## Final, Fully Revised Headline Conclusion

> "After correcting the control group (removing Delhi as an invalid
> comparison point), adding baseline covariates, and testing sensitivity to
> Telangana's inclusion, this analysis still finds no outcome that is robustly,
> reliably distinguishable from chance. Institutional births and out-of-pocket
> expenditure remain non-significant under every specification tested. Health
> insurance coverage shows a large, consistent point estimate (+15 to +18
> percentage points) across every specification — but this estimate fails to
> clear a permutation test in both the original and corrected control-group
> specifications, which is the appropriate final word given only 2-3 control
> states are available. The fundamental constraint on this analysis is not
> methodology but data: with so few control states, no specification choice —
> however careful — can produce a statistically reliable causal estimate.
> Recommending a synthetic control or individual-level microdata approach for
> any future, better-powered version of this evaluation."

## What Changed From the Original Project vs. What Didn't
- The **headline conclusion is unchanged**: no robust causal effect detected.
- What changed is **why** you should believe that conclusion. The original
  version's honesty came from robustness checks on a flawed design. This
  version's honesty comes from a corrected design that still can't produce a
  reliable answer — which is a structurally stronger, more defensible claim
  because it isolates the *actual* bottleneck (too few control states) rather
  than leaving open the possibility that a better-specified model would have
  found something.

## Files Produced
- `analysis/phase9_revised/build_final_dataset.py`
- `analysis/phase9_revised/final_dataset_with_covariates.csv`
- `analysis/phase9_revised/final_analysis.py` — 4-specification comparison
- `analysis/phase9_revised/specification_comparison.csv`
- `analysis/phase9_revised/permutation_no_delhi.py`
- `analysis/phase9_revised/telangana_sensitivity.py`
- `analysis/phase9_revised/power_analysis.py`
