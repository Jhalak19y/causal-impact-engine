import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')

df = pd.read_csv("data/processed/analysis_ready_dataset.csv")
main = df[df['Group'].isin(['Treatment', 'Control'])].copy()

# ---- Summary table ----
summary = main.groupby('Group').agg(
    n_districts=('District', 'count'),
    inst_births_nfhs4=('inst_births_nfhs4', 'mean'),
    inst_births_nfhs5=('inst_births_nfhs5', 'mean'),
    change_inst_births=('change_inst_births', 'mean'),
    insurance_nfhs4=('insurance_coverage_nfhs4', 'mean'),
    insurance_nfhs5=('insurance_coverage_nfhs5', 'mean'),
    change_insurance=('change_insurance_coverage', 'mean'),
    oop_nfhs4=('oop_expenditure_nfhs4', 'mean'),
    oop_nfhs5=('oop_expenditure_nfhs5', 'mean'),
    change_oop=('change_oop_expenditure', 'mean'),
).round(2)

print(summary.T)
summary.T.to_csv("analysis/phase3/naive_summary_table.csv")

# ---- The naive comparison (WRONG method, shown deliberately) ----
naive_effect_inst_births = summary.loc['Treatment', 'change_inst_births'] - summary.loc['Control', 'change_inst_births']
naive_effect_insurance = summary.loc['Treatment', 'change_insurance'] - summary.loc['Control', 'change_insurance']
naive_effect_oop = summary.loc['Treatment', 'change_oop'] - summary.loc['Control', 'change_oop']

print(f"\nNAIVE 'effect' estimates (Treatment change minus Control change):")
print(f"Institutional births: {naive_effect_inst_births:.2f} percentage points")
print(f"Insurance coverage:   {naive_effect_insurance:.2f} percentage points")
print(f"Out-of-pocket expenditure: Rs {naive_effect_oop:.2f}")

# ---- Chart 1: Institutional births, before/after, treatment vs control ----
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

groups = ['Control', 'Treatment']
colors = ['#94a3b8', '#2563eb']

for ax, (metric_pre, metric_post, title, ylabel) in zip(axes, [
    ('inst_births_nfhs4', 'inst_births_nfhs5', 'Institutional Births (%)', '% of births'),
]):
    x = range(len(groups))
    pre_vals = [summary.loc[g, metric_pre] for g in groups]
    post_vals = [summary.loc[g, metric_post] for g in groups]
    width = 0.35
    ax.bar([i - width/2 for i in x], pre_vals, width, label='NFHS-4 (2015-16)', color='#cbd5e1')
    ax.bar([i + width/2 for i in x], post_vals, width, label='NFHS-5 (2019-21)', color='#2563eb')
    ax.set_xticks(list(x))
    ax.set_xticklabels(groups)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.legend()
    for i, (pre, post) in enumerate(zip(pre_vals, post_vals)):
        ax.text(i - width/2, pre + 1, f'{pre:.1f}', ha='center', fontsize=9)
        ax.text(i + width/2, post + 1, f'{post:.1f}', ha='center', fontsize=9)

# Chart 2: insurance coverage
ax2 = axes[1]
pre_vals = [summary.loc[g, 'insurance_nfhs4'] for g in groups]
post_vals = [summary.loc[g, 'insurance_nfhs5'] for g in groups]
x = range(len(groups))
width = 0.35
ax2.bar([i - width/2 for i in x], pre_vals, width, label='NFHS-4 (2015-16)', color='#cbd5e1')
ax2.bar([i + width/2 for i in x], post_vals, width, label='NFHS-5 (2019-21)', color='#16a34a')
ax2.set_xticks(list(x))
ax2.set_xticklabels(groups)
ax2.set_title('Health Insurance/Scheme Coverage (%)')
ax2.set_ylabel('% of households')
ax2.legend()
for i, (pre, post) in enumerate(zip(pre_vals, post_vals)):
    ax2.text(i - width/2, pre + 1, f'{pre:.1f}', ha='center', fontsize=9)
    ax2.text(i + width/2, post + 1, f'{post:.1f}', ha='center', fontsize=9)

plt.tight_layout()
plt.savefig("analysis/phase3/naive_comparison_chart.png", dpi=150)
print("\nSaved chart to analysis/phase3/naive_comparison_chart.png")
