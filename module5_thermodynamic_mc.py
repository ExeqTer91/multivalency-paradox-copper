import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import json
import os

np.random.seed(42)

COLORS = {
    'cellulose': '#2166AC',
    'lignin':    '#B2182B',
    'pectin':    '#4DAC26',
    'lyocell':   '#7570B3',
    'neutral':   '#636363',
}

matplotlib.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 10,
    'axes.linewidth': 0.8,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
})

print("=" * 60)
print("MODULE 5: THERMODYNAMIC MODEL WITH MONTE CARLO UQ")
print("=" * 60)

n_mc = 100000

fibers = {
    'cotton': {
        'lignin_pct': 0.3,
        'cellulose_pct': 90.0,
        'pectin_pct': 1.2,
        'sigma_cell': {'mean': 6.5, 'std': 1.5},
        'sigma_lignin': {'mean': 0.02, 'std': 0.005},
        'sigma_pectin': {'mean': 0.08, 'std': 0.02},
        'observed_retention': 55.5,
    },
    'lyocell': {
        'lignin_pct': 0.0,
        'cellulose_pct': 99.0,
        'pectin_pct': 0.0,
        'sigma_cell': {'mean': 12.0, 'std': 2.0},
        'sigma_lignin': {'mean': 0.0, 'std': 0.0},
        'sigma_pectin': {'mean': 0.0, 'std': 0.0},
        'observed_retention': 83.7,
    },
    'linen': {
        'lignin_pct': 3.5,
        'cellulose_pct': 75.0,
        'pectin_pct': 2.0,
        'sigma_cell': {'mean': 8.5, 'std': 1.5},
        'sigma_lignin': {'mean': 0.21, 'std': 0.05},
        'sigma_pectin': {'mean': 0.13, 'std': 0.03},
        'observed_retention': 79.8,
    },
    'hemp': {
        'lignin_pct': 6.0,
        'cellulose_pct': 70.0,
        'pectin_pct': 0.9,
        'sigma_cell': {'mean': 7.5, 'std': 1.5},
        'sigma_lignin': {'mean': 0.36, 'std': 0.09},
        'sigma_pectin': {'mean': 0.06, 'std': 0.015},
        'observed_retention': None,
    },
    'jute': {
        'lignin_pct': 12.0,
        'cellulose_pct': 65.0,
        'pectin_pct': 0.2,
        'sigma_cell': {'mean': 6.0, 'std': 1.5},
        'sigma_lignin': {'mean': 0.72, 'std': 0.18},
        'sigma_pectin': {'mean': 0.01, 'std': 0.003},
        'observed_retention': 80.5,
    },
}

mc_results = {}

for fiber_name, fiber in fibers.items():
    retentions = []
    ka_effs = []

    for _ in range(n_mc):
        Ka_cell = max(1, np.random.lognormal(np.log(120), 0.5))
        Ka_lignin = max(1, np.random.lognormal(np.log(4100), 0.5))
        Ka_pectin = max(1, np.random.lognormal(np.log(8500), 0.5))

        sig_cell = max(0.01, np.random.normal(fiber['sigma_cell']['mean'], fiber['sigma_cell']['std']))
        sig_lig = max(0.0, np.random.normal(fiber['sigma_lignin']['mean'], fiber['sigma_lignin']['std']))
        sig_pec = max(0.0, np.random.normal(fiber['sigma_pectin']['mean'], fiber['sigma_pectin']['std']))

        kdetach = max(0.001, np.random.lognormal(np.log(0.05), 0.3))
        Cu0 = max(10, np.random.normal(100, 30))

        Ka_eff = (Ka_cell * sig_cell + Ka_lignin * sig_lig + Ka_pectin * sig_pec)
        ka_effs.append(Ka_eff)

        n_wash = 20
        fraction_retained = Ka_eff / (Ka_eff + kdetach * n_wash * Cu0)
        fraction_retained = min(max(fraction_retained, 0.0), 1.0)
        retentions.append(fraction_retained * 100)

    retentions = np.array(retentions)
    ka_effs = np.array(ka_effs)

    median_ret = np.median(retentions)
    ci_95 = np.percentile(retentions, [2.5, 97.5])
    ci_50 = np.percentile(retentions, [25, 75])

    mc_results[fiber_name] = {
        'median': round(median_ret, 2),
        'mean': round(np.mean(retentions), 2),
        'ci_95': [round(ci_95[0], 2), round(ci_95[1], 2)],
        'ci_50': [round(ci_50[0], 2), round(ci_50[1], 2)],
        'observed': fiber['observed_retention'],
        'within_95_ci': (fiber['observed_retention'] is not None and
                         ci_95[0] <= fiber['observed_retention'] <= ci_95[1]),
        'Ka_eff_median': round(np.median(ka_effs), 1),
        'Ka_eff_ci_95': [round(np.percentile(ka_effs, 2.5), 1),
                         round(np.percentile(ka_effs, 97.5), 1)],
        'retentions_array': retentions,
    }

    obs_str = f", Obs = {fiber['observed_retention']:.1f}%" if fiber['observed_retention'] else ""
    within_str = ""
    if fiber['observed_retention'] is not None:
        within_str = " ✓ within CI" if mc_results[fiber_name]['within_95_ci'] else " ✗ OUTSIDE CI"
    print(f"{fiber_name:>8s}: Median = {median_ret:.1f}%, 95% CI [{ci_95[0]:.1f}, {ci_95[1]:.1f}]{obs_str}{within_str}")

print("\n--- Ratio Analysis: Linen/Cotton ---")
ratio_samples = mc_results['linen']['retentions_array'] / mc_results['cotton']['retentions_array']
ratio_median = np.median(ratio_samples)
ratio_ci = np.percentile(ratio_samples, [2.5, 97.5])
prob_ratio_gt1 = np.mean(ratio_samples > 1.0)

print(f"Linen/Cotton ratio: median = {ratio_median:.3f}")
print(f"95% CI: [{ratio_ci[0]:.3f}, {ratio_ci[1]:.3f}]")
print(f"P(linen > cotton | model) = {prob_ratio_gt1:.4f}")

ratio_results = {
    'linen_cotton_ratio_median': round(ratio_median, 4),
    'linen_cotton_ratio_ci_95': [round(ratio_ci[0], 4), round(ratio_ci[1], 4)],
    'prob_linen_gt_cotton': round(prob_ratio_gt1, 4),
}

print("\n--- Jute/Cotton Ratio ---")
ratio_jc = mc_results['jute']['retentions_array'] / mc_results['cotton']['retentions_array']
print(f"Jute/Cotton ratio: median = {np.median(ratio_jc):.3f}, "
      f"P(jute>cotton) = {np.mean(ratio_jc > 1.0):.4f}")

ratio_results['jute_cotton_ratio_median'] = round(np.median(ratio_jc), 4)
ratio_results['prob_jute_gt_cotton'] = round(np.mean(ratio_jc > 1.0), 4)

os.makedirs('outputs/figures', exist_ok=True)
os.makedirs('outputs/data', exist_ok=True)

fig, ax = plt.subplots(figsize=(10, 6))
fiber_names = list(mc_results.keys())
positions = np.arange(len(fiber_names))
violin_data = [mc_results[f]['retentions_array'] for f in fiber_names]
violin_colors = [COLORS['cellulose'], COLORS['lyocell'], COLORS['lignin'], COLORS['lignin'], COLORS['lignin']]

parts = ax.violinplot(violin_data, positions=positions, showmedians=True, showextrema=False)
for i, pc in enumerate(parts['bodies']):
    pc.set_facecolor(violin_colors[i])
    pc.set_alpha(0.6)
parts['cmedians'].set_color('black')

for i, f in enumerate(fiber_names):
    obs = mc_results[f]['observed']
    if obs is not None:
        ax.scatter(i, obs, marker='D', s=100, color='red', zorder=5, edgecolors='black', linewidth=1)

ax.scatter([], [], marker='D', s=100, color='red', edgecolors='black', label='Observed value')
ax.set_xticks(positions)
ax.set_xticklabels([f.capitalize() for f in fiber_names])
ax.set_ylabel("Predicted Retention (%)")
ax.set_title("Monte Carlo Thermodynamic Model: Predicted vs Observed Retention\n(100,000 iterations)")
ax.legend()
ax.set_ylim(0, 100)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/figures/fig_mc_retention_violins.png', dpi=300)
plt.savefig('outputs/figures/fig_mc_retention_violins.pdf')
plt.close()
print("\nSaved: fig_mc_retention_violins.png/pdf")

fig, ax = plt.subplots(figsize=(7, 5))
ax.hist(ratio_samples, bins=80, density=True, color=COLORS['lignin'], alpha=0.7, edgecolor='white')
ax.axvline(1.0, color='black', linewidth=2, linestyle='--', label='Ratio = 1.0 (equal)')
ax.axvline(ratio_median, color=COLORS['pectin'], linewidth=2, label=f'Median = {ratio_median:.2f}')
ax.axvline(ratio_ci[0], color=COLORS['neutral'], linewidth=1.5, linestyle=':')
ax.axvline(ratio_ci[1], color=COLORS['neutral'], linewidth=1.5, linestyle=':', label='95% CI')
ax.set_xlabel("Linen/Cotton Retention Ratio")
ax.set_ylabel("Density")
ax.set_title(f"Distribution of Linen/Cotton Ratio\nP(ratio > 1) = {prob_ratio_gt1:.3f}")
ax.legend()
plt.tight_layout()
plt.savefig('outputs/figures/fig_mc_ratio_distribution.png', dpi=300)
plt.savefig('outputs/figures/fig_mc_ratio_distribution.pdf')
plt.close()
print("Saved: fig_mc_ratio_distribution.png/pdf")

save_results = {}
for f in mc_results:
    save_results[f] = {k: v for k, v in mc_results[f].items() if k != 'retentions_array'}
save_results['ratios'] = ratio_results

with open('outputs/data/mc_retention_results.json', 'w') as f:
    json.dump(save_results, f, indent=2, default=lambda x: bool(x) if isinstance(x, np.bool_) else str(x))

import csv
with open('outputs/data/mc_retention_results.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Fiber', 'Predicted_Median_%', 'CI_95_Low', 'CI_95_High', 'Observed_%', 'Within_95CI'])
    for fiber_name in mc_results:
        r = mc_results[fiber_name]
        writer.writerow([fiber_name, r['median'], r['ci_95'][0], r['ci_95'][1],
                         r['observed'] if r['observed'] else 'N/A', r['within_95_ci']])

print("Saved: mc_retention_results.json, mc_retention_results.csv")

print("\n" + "=" * 60)
print("MODULE 5 COMPLETE")
print("=" * 60)
