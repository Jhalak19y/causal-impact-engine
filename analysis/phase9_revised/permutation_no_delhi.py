import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

df = pd.read_csv("analysis/phase9_revised/final_dataset_with_covariates.csv")
main_all = df[df["Group"].isin(["Treatment", "Control"])].copy()
main_all["treatment"] = (main_all["Group"] == "Treatment").astype(int)
no_delhi = main_all[main_all["State"] != "NCT of Delhi"].copy()

def run_did_simple(data, col_pre, col_post, cluster_col="State"):
    pre = data[["State","District","treatment",col_pre]].rename(columns={col_pre:"y"}); pre["post"]=0
    post = data[["State","District","treatment",col_post]].rename(columns={col_post:"y"}); post["post"]=1
    long = pd.concat([pre,post], ignore_index=True)
    long["did"] = long["treatment"]*long["post"]
    model = smf.ols("y ~ treatment + post + did", data=long).fit(cov_type="cluster", cov_kwds={"groups": long[cluster_col]})
    return model.params["did"], model.pvalues["did"]

col_pre, col_post = "insurance_coverage_nfhs4", "insurance_coverage_nfhs5"
real_coef, real_pval = run_did_simple(no_delhi, col_pre, col_post)
print(f"Real DiD (Odisha+WB only): {real_coef:.2f}, clustered-SE p={real_pval:.4f}")

rng = np.random.default_rng(42)
states = no_delhi["State"].unique()
n_treatment_states = no_delhi[no_delhi["treatment"]==1]["State"].nunique()

placebo_coefs = []
for _ in range(1000):
    shuffled = rng.permutation(states)
    fake_treatment = set(shuffled[:n_treatment_states])
    temp = no_delhi.copy()
    temp["treatment"] = temp["State"].isin(fake_treatment).astype(int)
    try:
        c, p = run_did_simple(temp, col_pre, col_post)
        placebo_coefs.append(c)
    except Exception:
        continue

placebo_coefs = np.array(placebo_coefs)
perm_pval = np.mean(np.abs(placebo_coefs) >= np.abs(real_coef))
print(f"Permutation p-value (Odisha+WB only, 1000 iterations): {perm_pval:.4f}")
print(f"(compare to old permutation p-value with Delhi included: 0.277)")

np.save("analysis/phase9_revised/permutation_no_delhi_coefs.npy", placebo_coefs)
with open("analysis/phase9_revised/permutation_no_delhi_result.txt","w") as f:
    f.write(f"real_coef={real_coef:.4f}\nclustered_pval={real_pval:.4f}\npermutation_pval={perm_pval:.4f}\n")
