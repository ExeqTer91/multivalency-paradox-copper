import numpy as np
from scipy import stats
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
print("MODULE 7: DIELECTRIC ANALYSIS ROBUSTNESS")
print("=" * 60)

lignin_pct = np.array([0.0, 0.3, 3.5, 6.0])
epsilon_r  = np.array([1.56, 3.20, 8.15, 13.55])
labels = ['PET (≈0%)', 'Cotton (0.3%)', 'Flax (3.5%)', 'Hemp (6.0%)']

lignin_nat = np.array([0.3, 3.5, 6.0])
eps_nat    = np.array([3.20, 8.15, 13.55])

print("\n--- 1. Pearson Correlation ---")
r_all, p_all = stats.pearsonr(lignin_pct, epsilon_r)
r_nat, p_nat = stats.pearsonr(lignin_nat, eps_nat)
print(f"All 4 fibers: r = {r_all:.4f}, p = {p_all:.6f}")
print(f"Natural only (3): r = {r_nat:.4f}, p = {p_nat:.4f}")

print("\n--- 2. Jackknife Analysis ---")
jack_r = []
for i in range(len(lignin_pct)):
    mask = np.ones(len(lignin_pct), dtype=bool)
    mask[i] = False
    r, p = stats.pearsonr(lignin_pct[mask], epsilon_r[mask])
    jack_r.append(r)
    print(f"  Excluding {labels[i]}: r = {r:.4f}, p = {p:.4f}")

jack_mean = np.mean(jack_r)
jack_se = np.sqrt((len(jack_r) - 1) / len(jack_r) * np.sum((np.array(jack_r) - jack_mean)**2))
jack_ci = [jack_mean - 1.96 * jack_se, jack_mean + 1.96 * jack_se]
print(f"Jackknife mean r = {jack_mean:.4f}, SE = {jack_se:.4f}")
print(f"Jackknife 95% CI: [{jack_ci[0]:.4f}, {jack_ci[1]:.4f}]")

print("\n--- 3. Bootstrap CI ---")
n_boot = 100000
boot_r = []
for _ in range(n_boot):
    idx = np.random.choice(len(lignin_pct), size=len(lignin_pct), replace=True)
    if len(np.unique(idx)) >= 3:
        r, _ = stats.pearsonr(lignin_pct[idx], epsilon_r[idx])
        if not np.isnan(r):
            boot_r.append(r)

boot_r = np.array(boot_r)
r_ci = np.percentile(boot_r, [2.5, 97.5])
print(f"Bootstrap 95% CI: [{r_ci[0]:.4f}, {r_ci[1]:.4f}]")
print(f"Valid samples: {len(boot_r)}/{n_boot}")

print("\n--- 4. Linear Regression & Jute Prediction ---")
slope, intercept, r_val, p_val, se_slope = stats.linregress(lignin_pct, epsilon_r)
print(f"εr = {slope:.3f} × lignin% + {intercept:.3f}")
print(f"R² = {r_val**2:.4f}, p = {p_val:.6f}")

eps_pred_jute = slope * 12.0 + intercept
residuals = epsilon_r - (slope * lignin_pct + intercept)
rmse = np.sqrt(np.mean(residuals**2))
jute_observed = 4.72
jute_deviation = (jute_observed - eps_pred_jute) / rmse

print(f"\nJute prediction (12% lignin): εr = {eps_pred_jute:.2f}")
print(f"Jute observed: εr = {jute_observed:.2f}")
print(f"RMSE = {rmse:.3f}")
print(f"Jute deviation = {jute_deviation:.1f} σ")
print(f"  → Jute is a clear outlier ({abs(jute_deviation):.1f}σ below prediction)")
print(f"  → Consistent with twill weave artifact (Mustata 2014 used twill for jute)")

print("\n--- 5. Spearman Rank Correlation ---")
rho, p_rho = stats.spearmanr(lignin_pct, epsilon_r)
print(f"Spearman ρ = {rho:.4f}, p = {p_rho:.4f}")

rho_nat, p_rho_nat = stats.spearmanr(lignin_nat, eps_nat)
print(f"Natural only: ρ = {rho_nat:.4f}, p = {p_rho_nat:.4f}")

os.makedirs('outputs/figures', exist_ok=True)
os.makedirs('outputs/data', exist_ok=True)

fig, ax = plt.subplots(figsize=(8, 6))

x_line = np.linspace(-0.5, 14, 100)
y_line = slope * x_line + intercept

n = len(lignin_pct)
x_mean = np.mean(lignin_pct)
se_fit = rmse * np.sqrt(1/n + (x_line - x_mean)**2 / np.sum((lignin_pct - x_mean)**2))
se_pred = rmse * np.sqrt(1 + 1/n + (x_line - x_mean)**2 / np.sum((lignin_pct - x_mean)**2))

t_crit = stats.t.ppf(0.975, n - 2)
ci_upper = y_line + t_crit * se_fit
ci_lower = y_line - t_crit * se_fit
pi_upper = y_line + t_crit * se_pred
pi_lower = y_line - t_crit * se_pred

ax.fill_between(x_line, pi_lower, pi_upper, alpha=0.1, color=COLORS['cellulose'], label='95% Prediction')
ax.fill_between(x_line, ci_lower, ci_upper, alpha=0.25, color=COLORS['cellulose'], label='95% Confidence')
ax.plot(x_line, y_line, color=COLORS['cellulose'], linewidth=2, label=f'εr = {slope:.2f}·L% + {intercept:.2f}')

for i, (x, y, lab) in enumerate(zip(lignin_pct, epsilon_r, labels)):
    ax.scatter(x, y, s=100, color=COLORS['lignin'], zorder=5, edgecolors='black', linewidth=1)
    ax.annotate(lab, (x, y), textcoords="offset points", xytext=(8, 8), fontsize=8)

ax.scatter(12.0, jute_observed, s=120, marker='X', color='red', zorder=5,
           edgecolors='black', linewidth=1, label=f'Jute observed ({jute_deviation:.1f}σ)')
ax.annotate('Jute (12%)\ntwill weave', (12.0, jute_observed),
            textcoords="offset points", xytext=(8, -15), fontsize=8, color='red')

ax.scatter(12.0, eps_pred_jute, s=80, marker='^', color=COLORS['pectin'], zorder=5,
           edgecolors='black', linewidth=1, label=f'Jute predicted = {eps_pred_jute:.1f}')

ax.set_xlabel("Lignin Content (%)")
ax.set_ylabel("Relative Permittivity (εr) at 50 Hz")
ax.set_title(f"Dielectric–Lignin Correlation (Mustata et al. 2014)\n"
             f"r = {r_all:.3f}, R² = {r_all**2:.3f}, p = {p_all:.1e}")
ax.legend(fontsize=8, loc='upper left')
ax.set_xlim(-1, 15)
ax.set_ylim(-2, 30)
ax.grid(alpha=0.2)

plt.tight_layout()
plt.savefig('outputs/figures/fig_dielectric_regression.png', dpi=300)
plt.savefig('outputs/figures/fig_dielectric_regression.pdf')
plt.close()
print("\nSaved: fig_dielectric_regression.png/pdf")

results = {
    'pearson_all': {'r': round(r_all, 6), 'p': round(p_all, 8), 'R2': round(r_all**2, 6)},
    'pearson_natural': {'r': round(r_nat, 6), 'p': round(p_nat, 6)},
    'spearman_all': {'rho': round(rho, 4), 'p': round(p_rho, 4)},
    'spearman_natural': {'rho': round(rho_nat, 4), 'p': round(p_rho_nat, 4)},
    'regression': {
        'slope': round(slope, 4),
        'intercept': round(intercept, 4),
        'se_slope': round(se_slope, 4),
        'rmse': round(rmse, 4),
    },
    'jute_analysis': {
        'predicted': round(eps_pred_jute, 2),
        'observed': jute_observed,
        'deviation_sigma': round(jute_deviation, 2),
    },
    'jackknife': {
        'mean_r': round(jack_mean, 4),
        'se': round(jack_se, 4),
        'ci_95': [round(jack_ci[0], 4), round(jack_ci[1], 4)],
        'individual': [{'excluded': labels[i], 'r': round(jack_r[i], 4)} for i in range(len(jack_r))],
    },
    'bootstrap': {
        'ci_95': [round(r_ci[0], 4), round(r_ci[1], 4)],
        'n_valid': len(boot_r),
    }
}

with open('outputs/data/dielectric_robustness.json', 'w') as f:
    json.dump(results, f, indent=2)
print("Saved: dielectric_robustness.json")

print("\n" + "=" * 60)
print("MODULE 7 COMPLETE")
print("=" * 60)
