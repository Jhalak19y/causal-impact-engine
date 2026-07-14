import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

df = pd.read_csv("analysis/phase9_revised/final_dataset_with_covariates.csv")
main_all = df[df["Group"].isin(["Treatment", "Control"])].copy()
main_all["treatment"] = (main_all["Group"] == "Treatment").astype(int)

OUTCOMES = {
    "inst_births": ("inst_births_nfhs4", "inst_births_nfhs5", "Institutional births (%)"),
    "insurance_coverage": ("insurance_coverage_nfhs4", "insurance_coverage_nfhs5", "Insurance coverage (%)"),
    "oop_expenditure": ("oop_expenditure_nfhs4", "oop_expenditure_nfhs5", "OOP expenditure (Rs)"),
}


def build_long(data, col_pre, col_post, covariates=None):
    keep_cols = ["State", "District", "treatment"] + (covariates or [])
    pre = data[keep_cols + [col_pre]].rename(columns={col_pre: "y"})
    pre["post"] = 0
    post = data[keep_cols + [col_post]].rename(columns={col_post: "y"})
    post["post"] = 1
    long = pd.concat([pre, post], ignore_index=True)
    long["did"] = long["treatment"] * long["post"]
    return long


def run_did(data, col_pre, col_post, covariates=None, cluster_col="State"):
    long = build_long(data, col_pre, col_post, covariates)
    formula = "y ~ treatment + post + did"
    if covariates:
        for cov in covariates:
            long[f"{cov}_x_post"] = long[cov] * long["post"]
            formula += f" + {cov} + {cov}_x_post"
    model = smf.ols(formula, data=long).fit(cov_type="cluster", cov_kwds={"groups": long[cluster_col]})
    coef, se, pval = model.params["did"], model.bse["did"], model.pvalues["did"]
    ci_lo, ci_hi = model.conf_int().loc["did"]
    return {"coef": coef, "se": se, "pval": pval, "ci_low": ci_lo, "ci_high": ci_hi, "n": len(data)}


COVARIATES = ["literacy_baseline", "electricity_baseline", "young_pop_baseline"]

print("="*80)
print("SPECIFICATION COMPARISON: Does dropping Delhi and adding covariates change the story?")
print("="*80)

results = []
for key, (col_pre, col_post, label) in OUTCOMES.items():
    # Spec 1: Original (Delhi + Odisha + WB as control, no covariates) -- the OLD headline
    r1 = run_did(main_all, col_pre, col_post)

    # Spec 2: Delhi excluded (Odisha + WB only), no covariates -- addresses "Delhi isn't comparable"
    no_delhi = main_all[main_all["State"] != "NCT of Delhi"]
    r2 = run_did(no_delhi, col_pre, col_post)

    # Spec 3: Delhi excluded + baseline covariates -- the senior-analyst final spec
    r3 = run_did(no_delhi, col_pre, col_post, covariates=COVARIATES)

    # Spec 4: Full sample (with Delhi) + covariates, for completeness
    r4 = run_did(main_all, col_pre, col_post, covariates=COVARIATES)

    for spec_name, r in [
        ("1. Original (Delhi+Odisha+WB, no covariates)", r1),
        ("2. Drop Delhi (Odisha+WB only, no covariates)", r2),
        ("3. Drop Delhi + baseline covariates (FINAL)", r3),
        ("4. Keep Delhi + baseline covariates", r4),
    ]:
        results.append({"outcome": label, "spec": spec_name, **r})

results_df = pd.DataFrame(results)
pd.set_option("display.width", 140)
for outcome in results_df["outcome"].unique():
    print(f"\n--- {outcome} ---")
    print(results_df[results_df["outcome"] == outcome][["spec", "coef", "se", "pval", "ci_low", "ci_high", "n"]]
          .to_string(index=False))

results_df.to_csv("analysis/phase9_revised/specification_comparison.csv", index=False)
