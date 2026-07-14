import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

df = pd.read_csv("analysis/phase9_revised/final_dataset_with_covariates.csv")

def run_did_simple(data, col_pre, col_post, cluster_col="State"):
    pre = data[["State","District","treatment",col_pre]].rename(columns={col_pre:"y"}); pre["post"]=0
    post = data[["State","District","treatment",col_post]].rename(columns={col_post:"y"}); post["post"]=1
    long = pd.concat([pre,post], ignore_index=True)
    long["did"] = long["treatment"]*long["post"]
    model = smf.ols("y ~ treatment + post + did", data=long).fit(cov_type="cluster", cov_kwds={"groups": long[cluster_col]})
    return model.params["did"], model.pvalues["did"], model.conf_int().loc["did"]

col_pre, col_post = "insurance_coverage_nfhs4", "insurance_coverage_nfhs5"

print("TELANGANA SENSITIVITY (Insurance coverage outcome, Odisha+WB control):")
base = df[df["Group"].isin(["Treatment","Control"])].copy()
base = base[base["State"] != "NCT of Delhi"]
base["treatment"] = (base["Group"]=="Treatment").astype(int)

# Version A: Telangana excluded (our main choice)
coef, pval, ci = run_did_simple(base, col_pre, col_post)
print(f"A) Telangana excluded:  DiD={coef:.2f}  p={pval:.4f}  CI=[{ci[0]:.2f},{ci[1]:.2f}]")

# Version B: Telangana included as treatment
tel = df[df["Group"]=="Excluded"].copy()
tel["treatment"] = 1
withB = pd.concat([base, tel], ignore_index=True)
coef, pval, ci = run_did_simple(withB, col_pre, col_post)
print(f"B) Telangana as treatment: DiD={coef:.2f}  p={pval:.4f}  CI=[{ci[0]:.2f},{ci[1]:.2f}]")

# Version C: Telangana included as control
telC = df[df["Group"]=="Excluded"].copy()
telC["treatment"] = 0
withC = pd.concat([base, telC], ignore_index=True)
coef, pval, ci = run_did_simple(withC, col_pre, col_post)
print(f"C) Telangana as control:   DiD={coef:.2f}  p={pval:.4f}  CI=[{ci[0]:.2f},{ci[1]:.2f}]")
print("\nNote: Telangana's own NFHS-4 data has a known quality issue (flagged in Phase 2),")
print("so version A (excluded) remains the recommended choice regardless of B/C above.")
