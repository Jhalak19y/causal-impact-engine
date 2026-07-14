import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

df = pd.read_csv("data/processed/analysis_ready_dataset.csv")
main = df[df['Group'].isin(['Treatment', 'Control'])].copy()
main['treatment'] = (main['Group'] == 'Treatment').astype(int)

outcomes = {
    'inst_births': ('Institutional births (%)', 'inst_births_nfhs4', 'inst_births_nfhs5'),
    'insurance_coverage': ('Insurance/scheme coverage (%)', 'insurance_coverage_nfhs4', 'insurance_coverage_nfhs5'),
    'oop_expenditure': ('Out-of-pocket delivery expenditure (Rs)', 'oop_expenditure_nfhs4', 'oop_expenditure_nfhs5'),
}

results_summary = []

for key, (label, col_pre, col_post) in outcomes.items():
    # Reshape to long format: one row per district per time period
    pre = main[['State', 'District', 'treatment', col_pre]].rename(columns={col_pre: 'y'})
    pre['post'] = 0
    post = main[['State', 'District', 'treatment', col_post]].rename(columns={col_post: 'y'})
    post['post'] = 1
    long = pd.concat([pre, post], ignore_index=True)
    long['did'] = long['treatment'] * long['post']

    # OLS with clustered standard errors by State (districts within a state aren't independent)
    model = smf.ols('y ~ treatment + post + did', data=long).fit(
        cov_type='cluster', cov_kwds={'groups': long['State']}
    )

    coef = model.params['did']
    se = model.bse['did']
    pval = model.pvalues['did']
    ci_low, ci_high = model.conf_int().loc['did']

    print(f"\n=== {label} ===")
    print(model.summary().tables[1])
    print(f"\nDiD estimate: {coef:.2f}  (95% CI: {ci_low:.2f} to {ci_high:.2f}, p={pval:.4f})")

    results_summary.append({
        'outcome': label,
        'did_estimate': round(coef, 2),
        'std_error': round(se, 2),
        'ci_low': round(ci_low, 2),
        'ci_high': round(ci_high, 2),
        'p_value': round(pval, 4),
        'significant_at_5pct': pval < 0.05
    })

results_df = pd.DataFrame(results_summary)
results_df.to_csv("analysis/phase4/did_results_summary.csv", index=False)
print("\n\n=== FINAL DiD RESULTS TABLE ===")
print(results_df.to_string(index=False))
