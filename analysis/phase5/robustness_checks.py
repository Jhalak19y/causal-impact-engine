import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

df = pd.read_csv("data/processed/analysis_ready_dataset.csv")
main = df[df['Group'].isin(['Treatment', 'Control'])].copy()
main['treatment'] = (main['Group'] == 'Treatment').astype(int)

def run_did(data, col_pre, col_post, cluster_col='State'):
    pre = data[['State','District','treatment', col_pre]].rename(columns={col_pre:'y'})
    pre['post'] = 0
    post = data[['State','District','treatment', col_post]].rename(columns={col_post:'y'})
    post['post'] = 1
    long = pd.concat([pre, post], ignore_index=True)
    long['did'] = long['treatment'] * long['post']
    model = smf.ols('y ~ treatment + post + did', data=long).fit(
        cov_type='cluster', cov_kwds={'groups': long[cluster_col]}
    )
    coef = model.params['did']; se = model.bse['did']; pval = model.pvalues['did']
    ci = model.conf_int().loc['did']
    return coef, se, pval, ci[0], ci[1]

print("="*70)
print("CHECK 1: PLACEBO OUTCOME TEST")
print("="*70)
print("Testing an outcome PM-JAY should NOT plausibly affect: household electricity access")

# Pull placebo indicator from raw data and merge
raw = pd.read_csv("data/raw/NFHS/India.csv", low_memory=False)
raw.columns = [c.strip() for c in raw.columns]
raw['State'] = raw['State'].str.strip()
placebo = raw[raw['Indicator']=='Population living in households with electricity (%)'][
    ['State','District','NFHS 4','NFHS 5']
].rename(columns={'NFHS 4':'electricity_nfhs4','NFHS 5':'electricity_nfhs5'})

placebo_merged = main.merge(placebo, on=['State','District'], how='left')
missing = placebo_merged['electricity_nfhs4'].isna().sum()
print(f"Districts with missing electricity data after merge: {missing}")
placebo_merged = placebo_merged.dropna(subset=['electricity_nfhs4','electricity_nfhs5'])

coef, se, pval, ci_lo, ci_hi = run_did(placebo_merged, 'electricity_nfhs4', 'electricity_nfhs5')
print(f"Placebo DiD estimate (electricity access): {coef:.2f} pts (95% CI: {ci_lo:.2f} to {ci_hi:.2f}, p={pval:.4f})")
print("Interpretation: if this is NOT significant, it supports that our design isn't just")
print("picking up generic differences between treatment/control states.\n")

print("="*70)
print("CHECK 2: LEAVE-ONE-CONTROL-STATE-OUT")
print("="*70)
control_states = main[main['Group']=='Control']['State'].unique()
print(f"Control states: {list(control_states)}\n")

for outcome_key, (col_pre, col_post) in {
    'inst_births': ('inst_births_nfhs4','inst_births_nfhs5'),
    'insurance_coverage': ('insurance_coverage_nfhs4','insurance_coverage_nfhs5'),
    'oop_expenditure': ('oop_expenditure_nfhs4','oop_expenditure_nfhs5'),
}.items():
    print(f"--- Outcome: {outcome_key} ---")
    for drop_state in control_states:
        subset = main[main['State'] != drop_state]
        coef, se, pval, ci_lo, ci_hi = run_did(subset, col_pre, col_post)
        sig = "significant" if pval < 0.05 else "not significant"
        print(f"  Dropping {drop_state:15s}: DiD = {coef:8.2f}  p={pval:.4f}  ({sig})")
    print()

print("="*70)
print("CHECK 3: PERMUTATION TEST (randomization inference)")
print("="*70)
print("Randomly reassigning treatment/control labels 1000 times to build a null distribution.")

np.random.seed(42)
n_permutations = 1000

# Focus on insurance_coverage since it's the one significant result
states = main['State'].unique()
n_treatment_states = main[main['treatment']==1]['State'].nunique()

real_coef, _, real_pval, _, _ = run_did(main, 'insurance_coverage_nfhs4', 'insurance_coverage_nfhs5')

placebo_coefs = []
for i in range(n_permutations):
    shuffled_states = np.random.permutation(states)
    fake_treatment_states = set(shuffled_states[:n_treatment_states])
    temp = main.copy()
    temp['treatment'] = temp['State'].isin(fake_treatment_states).astype(int)
    try:
        coef, _, _, _, _ = run_did(temp, 'insurance_coverage_nfhs4', 'insurance_coverage_nfhs5')
        placebo_coefs.append(coef)
    except Exception:
        continue

placebo_coefs = np.array(placebo_coefs)
p_value_perm = np.mean(np.abs(placebo_coefs) >= np.abs(real_coef))
print(f"Real DiD estimate (insurance coverage): {real_coef:.2f}")
print(f"Permutation-based p-value: {p_value_perm:.4f}")
print(f"(fraction of {len(placebo_coefs)} random relabelings producing an estimate at least as extreme)")

np.save("analysis/phase5/permutation_coefs.npy", placebo_coefs)

with open("analysis/phase5/robustness_results.txt", "w") as f:
    f.write(f"Placebo outcome (electricity) DiD: {coef:.2f}, p={pval:.4f}\n")
    f.write(f"Permutation test p-value for insurance coverage: {p_value_perm:.4f}\n")
    f.write(f"Real insurance coverage DiD: {real_coef:.2f}, parametric p={real_pval:.4f}\n")
