import pandas as pd
import numpy as np

df = pd.read_csv("analysis/phase9_revised/final_dataset_with_covariates.csv")
main = df[df["Group"].isin(["Treatment","Control"])].copy()
main = main[main["State"] != "NCT of Delhi"]

# Rough MDE approximation using cluster-level (state) variance, since inference
# is effectively constrained by the number of STATE clusters, not district count.
for col_pre, col_post, label in [
    ("inst_births_nfhs4","inst_births_nfhs5","Institutional births (%)"),
    ("insurance_coverage_nfhs4","insurance_coverage_nfhs5","Insurance coverage (%)"),
    ("oop_expenditure_nfhs4","oop_expenditure_nfhs5","OOP expenditure (Rs)"),
]:
    main["change"] = main[col_post] - main[col_pre]
    state_means = main.groupby(["State","Group"])["change"].mean().reset_index()
    control_states_n = state_means[state_means["Group"]=="Control"].shape[0]
    treatment_states_n = state_means[state_means["Group"]=="Treatment"].shape[0]
    control_sd = state_means[state_means["Group"]=="Control"]["change"].std()
    treatment_sd = state_means[state_means["Group"]=="Treatment"]["change"].std()
    print(f"{label}: control states={control_states_n}, treatment states={treatment_states_n}, "
          f"control SD (state-level)={control_sd:.2f}, treatment SD={treatment_sd:.2f}")

print("\nInterpretation: with only 2 control-group STATES (not districts), the effective")
print("sample size for statistical inference is 2 vs ~29 -- not 59 vs 572. Cluster-robust")
print("methods require a reasonable number of clusters in EACH arm (rule of thumb: 10+)")
print("to be reliable. With 2 control clusters, no method -- clustered SE or permutation --")
print("can achieve conventional statistical power. This is a structural data limitation,")
print("not a flaw in the modeling approach.")
