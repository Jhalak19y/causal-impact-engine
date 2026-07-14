"""
Shared Difference-in-Differences computation utilities.
Used by both the analysis scripts (Phase 4/5) and the Streamlit dashboard (Phase 6),
so the dashboard always reflects the exact same method as the written analysis.
"""
import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

OUTCOMES = {
    "Institutional births (%)": ("inst_births_nfhs4", "inst_births_nfhs5", "%"),
    "Insurance/scheme coverage (%)": ("insurance_coverage_nfhs4", "insurance_coverage_nfhs5", "%"),
    "Out-of-pocket delivery expenditure (Rs)": ("oop_expenditure_nfhs4", "oop_expenditure_nfhs5", "Rs"),
}


COVARIATES = ["literacy_baseline", "electricity_baseline", "young_pop_baseline"]


def load_data(path="data/processed/final_dataset_with_covariates.csv", exclude_delhi=True):
    """
    Loads the FINAL, corrected dataset. Delhi is excluded by default from the
    control group -- a dense, fully urban city-state is not a valid comparison
    point against large, rural treatment states like Bihar or UP. See
    analysis/phase9_revised/FINAL_ANALYSIS.md for the full justification.
    """
    df = pd.read_csv(path)
    main = df[df["Group"].isin(["Treatment", "Control"])].copy()
    if exclude_delhi:
        main = main[main["State"] != "NCT of Delhi"]
    main["treatment"] = (main["Group"] == "Treatment").astype(int)
    return main


def run_did(data, col_pre, col_post, covariates=None, cluster_col="State"):
    """Runs the core DiD regression and returns coefficient, SE, p-value, and CI.
    If covariates are supplied, they're interacted with 'post' to absorb some
    differential-trend risk from observed baseline differences."""
    keep_cols = ["State", "District", "treatment"] + (covariates or [])
    pre = data[keep_cols + [col_pre]].rename(columns={col_pre: "y"})
    pre["post"] = 0
    post = data[keep_cols + [col_post]].rename(columns={col_post: "y"})
    post["post"] = 1
    long = pd.concat([pre, post], ignore_index=True)
    long["did"] = long["treatment"] * long["post"]

    formula = "y ~ treatment + post + did"
    if covariates:
        for cov in covariates:
            long[f"{cov}_x_post"] = long[cov] * long["post"]
            formula += f" + {cov} + {cov}_x_post"

    model = smf.ols(formula, data=long).fit(
        cov_type="cluster", cov_kwds={"groups": long[cluster_col]}
    )
    coef = model.params["did"]
    se = model.bse["did"]
    pval = model.pvalues["did"]
    ci_low, ci_high = model.conf_int().loc["did"]
    return {"coef": coef, "se": se, "pval": pval, "ci_low": ci_low, "ci_high": ci_high}


def naive_effect(data, col_pre, col_post):
    """The naive 'just subtract the changes' estimate, for comparison."""
    grouped = data.groupby("Group").apply(
        lambda g: (g[col_post] - g[col_pre]).mean()
    )
    return grouped.get("Treatment", np.nan) - grouped.get("Control", np.nan), grouped


def leave_one_out(data, col_pre, col_post):
    """Re-runs the DiD dropping each control state one at a time."""
    control_states = data[data["Group"] == "Control"]["State"].unique()
    results = []
    full = run_did(data, col_pre, col_post)
    results.append({"scenario": "Full sample", **full})
    for state in control_states:
        subset = data[data["State"] != state]
        r = run_did(subset, col_pre, col_post)
        results.append({"scenario": f"Drop {state}", **r})
    return pd.DataFrame(results)


def permutation_test(data, col_pre, col_post, n_permutations=500, seed=42):
    """Randomization inference: shuffles treatment labels to build a null distribution."""
    rng = np.random.default_rng(seed)
    states = data["State"].unique()
    n_treatment_states = data[data["treatment"] == 1]["State"].nunique()

    real = run_did(data, col_pre, col_post)

    placebo_coefs = []
    for _ in range(n_permutations):
        shuffled = rng.permutation(states)
        fake_treatment = set(shuffled[:n_treatment_states])
        temp = data.copy()
        temp["treatment"] = temp["State"].isin(fake_treatment).astype(int)
        try:
            r = run_did(temp, col_pre, col_post)
            placebo_coefs.append(r["coef"])
        except Exception:
            continue

    placebo_coefs = np.array(placebo_coefs)
    perm_pval = np.mean(np.abs(placebo_coefs) >= np.abs(real["coef"]))
    return real, placebo_coefs, perm_pval
