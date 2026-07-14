# Phase 5 Summary — Robustness Checks

## Why This Phase Matters Most
Phase 4 found one statistically significant result: PM-JAY adoption associated
with a +14.46 point increase in insurance coverage (p=0.018). Before trusting
that number, a rigorous analysis has to ask: **does this result survive being
stress-tested?** It does not fully survive — and that finding is the single
most important, most credibility-building result in this entire project.

## Check 1: Placebo Outcome Test
**Logic:** Test an outcome PM-JAY should have no plausible effect on — household
electricity access. If the DiD design finds a "significant effect" here too,
that's a red flag that the design is picking up generic state-level differences,
not a real policy effect.

**Result:** DiD estimate = −9.38 points, p = 0.524 (not significant).

**Interpretation:** This is a good sign — the design does NOT manufacture fake
effects out of thin air on an unrelated outcome. This supports (but does not
prove) that the design has some validity.

## Check 2: Leave-One-Control-State-Out
**Logic:** The control group is only 3 states (Odisha, Delhi, West Bengal).
If dropping any single one of them changes the conclusion, the original result
is fragile — likely driven by one state's particular circumstances rather than
a genuine, generalizable effect.

**Result for insurance coverage (the one "significant" outcome from Phase 4):**

| Sample | DiD Estimate | p-value | Significant? |
|---|---|---|---|
| Full sample (3 control states) | +14.46 | 0.018 | Yes |
| Drop Delhi | +18.39 | <0.001 | Yes |
| Drop Odisha | +10.20 | 0.257 | **No** |
| Drop West Bengal | +12.59 | 0.114 | **No** |

**This is the critical finding of the project.** The "significant" result from
Phase 4 **does not hold up** when Odisha or West Bengal is removed from the
control group. That means the original significance was substantially driven
by the specific combination of these three states — not a robust, general
pattern. With a control group this small, a single state's inclusion or
exclusion can flip the conclusion. See `leave_one_out_chart.png`.

Institutional births and out-of-pocket expenditure were already non-significant
in Phase 4 and remain non-significant across every leave-one-out variation —
those null conclusions are, if anything, more solid than the insurance result.

## Check 3: Permutation Test (Randomization Inference)
**Logic:** Randomly reassign which states count as "treatment" vs "control"
1,000 times (respecting the same group sizes), rerun the DiD each time, and
see how often a random relabeling produces an estimate as large as the real
one. This doesn't rely on the same statistical assumptions as clustered
standard errors, so it's a good independent check — especially valuable when,
as here, there are very few clusters (only 3 control states).

**Result:** The real estimate was +14.46. Under random relabeling,
**27.7% of random permutations produced an estimate at least as extreme.**
See `permutation_test_chart.png`.

**Interpretation:** A permutation p-value of 0.277 is far from conventional
significance thresholds (typically 0.05 or 0.10). This directly contradicts
the p=0.018 from Phase 4's clustered-SE regression. The likely explanation:
**with only 3 control-group clusters, cluster-robust standard errors are known
to be unreliable and can understate true uncertainty** — a well-documented
issue in applied econometrics. The permutation test, which makes no such
assumption, is the more trustworthy check here, and it says: **this result is
not clearly distinguishable from noise.**

## Revised, Fully Honest Conclusion
Putting Phases 3 through 5 together, the responsible headline finding is:

> **"Using a district-level Difference-in-Differences design comparing PM-JAY
> adopting states to Odisha, Delhi, and West Bengal, this analysis does not
> find robust evidence that PM-JAY adoption caused significant changes in
> institutional births, out-of-pocket delivery costs, or health insurance
> coverage. An initial positive, statistically significant result for
> insurance coverage did not survive either a leave-one-state-out check or a
> permutation test, and is likely explained by the small number of control
> states (three) rather than a genuine, generalizable policy effect. A
// placebo test on an unrelated outcome (electricity access) found no spurious
> effect, suggesting the overall design isn't fundamentally broken — it simply
> lacks the statistical power, given so few control states, to detect an
> effect with confidence either way."**

## Why This Is a Better Result for Your Portfolio Than a Clean "It Worked" Finding
Any project can report "the DiD coefficient was significant, policy works."
Very few fresher-level projects **run the checks that would catch a fragile
result, and then honestly report when the result doesn't survive.** This is
precisely the skill separating a data analyst who produces defensible findings
from one who produces impressive-looking but brittle ones. In an interview,
this project lets you say: *"I found an interesting result, tested whether it
would hold up, found it didn't, and reported that honestly rather than the
more impressive-sounding but unreliable headline number."* That is a genuinely
rare and valuable thing to be able to say.

## Files Produced
- `analysis/phase5/robustness_checks.py` — all three checks
- `analysis/phase5/robustness_results.txt` — raw output
- `analysis/phase5/permutation_test_chart.png`
- `analysis/phase5/leave_one_out_chart.png`

## Next: Phase 6 (Dashboard) and Phase 7 (Policy Brief)
The policy brief in Phase 7 should lead with this honest, uncertainty-aware
conclusion — not the more dramatic (and fragile) Phase 4 headline number.
