import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')

results = pd.read_csv("analysis/phase4/did_results_summary.csv")

fig, ax = plt.subplots(figsize=(8, 4.5))
y_pos = range(len(results))

for i, row in results.iterrows():
    color = '#16a34a' if row['significant_at_5pct'] else '#94a3b8'
    ax.errorbar(row['did_estimate'], i, xerr=[[row['did_estimate']-row['ci_low']], [row['ci_high']-row['did_estimate']]],
                fmt='o', color=color, capsize=5, markersize=9, elinewidth=2)

ax.axvline(0, color='black', linewidth=1, linestyle='--')
ax.set_yticks(list(y_pos))
ax.set_yticklabels(['Institutional\nbirths (pts)', 'Insurance\ncoverage (pts)', 'OOP expenditure\n(Rs)'])
ax.set_xlabel('DiD Estimate (95% CI, clustered by state)')
ax.set_title('Difference-in-Differences Estimates: Effect of PM-JAY Adoption')

# annotate significance
for i, row in results.iterrows():
    label = f"{row['did_estimate']:.1f}" + (" *" if row['significant_at_5pct'] else " (n.s.)")
    ax.text(row['ci_high'] + (abs(row['ci_high'])*0.05 + 2), i, label, va='center', fontsize=9)

plt.tight_layout()
plt.savefig("analysis/phase4/did_forest_plot.png", dpi=150)
print("Saved chart")
