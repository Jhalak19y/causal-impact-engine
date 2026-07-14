import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')

placebo_coefs = np.load("analysis/phase5/permutation_coefs.npy")
real_coef = 14.46

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.hist(placebo_coefs, bins=40, color='#cbd5e1', edgecolor='white')
ax.axvline(real_coef, color='#dc2626', linewidth=2.5, label=f'Actual DiD estimate: {real_coef:.2f}')
ax.axvline(-real_coef, color='#dc2626', linewidth=1.5, linestyle='--', alpha=0.6)
ax.set_xlabel('DiD estimate under random treatment/control relabeling')
ax.set_ylabel('Frequency (out of 1000 permutations)')
ax.set_title('Permutation Test: Insurance Coverage DiD Estimate\nvs. Random Relabeling Null Distribution')
ax.legend()
plt.tight_layout()
plt.savefig("analysis/phase5/permutation_test_chart.png", dpi=150)
print("Saved permutation chart")

# Leave-one-out chart for insurance coverage
loo_data = {
    'Full sample': 14.46,
    'Drop Delhi': 18.39,
    'Drop Odisha': 10.20,
    'Drop West Bengal': 12.59,
}
fig2, ax2 = plt.subplots(figsize=(7, 4))
labels = list(loo_data.keys())
values = list(loo_data.values())
colors = ['#2563eb' if l=='Full sample' else '#94a3b8' for l in labels]
ax2.barh(labels, values, color=colors)
ax2.axvline(0, color='black', linewidth=0.8)
ax2.set_xlabel('DiD Estimate: Insurance Coverage (pts)')
ax2.set_title('Leave-One-Control-State-Out: Insurance Coverage Result')
for i, v in enumerate(values):
    ax2.text(v + 0.4, i, f'{v:.1f}', va='center')
plt.tight_layout()
plt.savefig("analysis/phase5/leave_one_out_chart.png", dpi=150)
print("Saved leave-one-out chart")
