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
print("MODULE 6: ξ_eff DECOMPOSITION VALIDATION")
print("=" * 60)

R = 8.314e-3
T = 298.15

dE_methanol = -45.0 * 4.184
dE_guaiacol = -19.7 * 4.184

Ka_site_ratio = np.exp(-(dE_guaiacol - dE_methanol) / (R * T))
sigma_ratio = 0.21 / 6.5
Ka_polymer_ratio = 4100 / 120

xi_eff = Ka_polymer_ratio / (sigma_ratio * Ka_site_ratio)

print(f"\n--- Point Estimates ---")
print(f"ΔE(methanol) = {-45.0:.1f} kcal/mol = {dE_methanol:.1f} kJ/mol")
print(f"ΔE(guaiacol) = {-19.7:.1f} kcal/mol = {dE_guaiacol:.1f} kJ/mol")
print(f"Ka_site ratio (lignin/cellulose): {Ka_site_ratio:.2e}")
print(f"  (This is << 1 because cellulose-OH binds Cu+ more strongly per site)")
print(f"Sigma ratio (lignin sites / cellulose sites): {sigma_ratio:.4f}")
print(f"Ka_polymer ratio (ITC): {Ka_polymer_ratio:.1f}")
print(f"\nξ_eff = Ka_polymer / (σ_ratio × Ka_site_ratio)")
print(f"ξ_eff = {Ka_polymer_ratio:.1f} / ({sigma_ratio:.4f} × {Ka_site_ratio:.2e})")
print(f"ξ_eff = {xi_eff:.2e}")

print(f"\n--- Decomposition Analysis ---")
rebinding = 30.0
local_conc = 10.0
cooperative = 8.0
product = rebinding * local_conc * cooperative
print(f"Claimed decomposition: {rebinding:.0f} × {local_conc:.0f} × {cooperative:.0f} = {product:.0f}")
print(f"Computed ξ_eff = {xi_eff:.2e}")
print(f"Ratio (computed/claimed): {xi_eff / product:.2f}")

print(f"\n--- Monte Carlo Uncertainty Propagation ---")
n_mc = 100000
xi_samples = []
component_samples = {'Ka_polymer': [], 'sigma': [], 'Ka_site': []}

for _ in range(n_mc):
    Ka_lig = np.random.lognormal(np.log(4100), 0.5)
    Ka_cel = np.random.lognormal(np.log(120), 0.5)
    sig_lig = max(0.01, np.random.normal(0.21, 0.05))
    sig_cel = max(0.5, np.random.normal(6.5, 1.5))
    dE_m = np.random.normal(-45.0, 3.0)
    dE_g = np.random.normal(-19.7, 3.0)

    Ka_sr = np.exp(-((dE_g - dE_m) * 4.184) / (R * T))
    sig_r = sig_lig / sig_cel
    Ka_pr = Ka_lig / Ka_cel

    xi = Ka_pr / (sig_r * Ka_sr)
    if xi > 0 and np.isfinite(xi):
        xi_samples.append(xi)
        component_samples['Ka_polymer'].append(Ka_pr)
        component_samples['sigma'].append(sig_r)
        component_samples['Ka_site'].append(Ka_sr)

xi_samples = np.array(xi_samples)
print(f"ξ_eff median: {np.median(xi_samples):.2e}")
print(f"ξ_eff mean: {np.mean(xi_samples):.2e}")
print(f"ξ_eff 95% CI: [{np.percentile(xi_samples, 2.5):.2e}, {np.percentile(xi_samples, 97.5):.2e}]")
print(f"ξ_eff IQR: [{np.percentile(xi_samples, 25):.2e}, {np.percentile(xi_samples, 75):.2e}]")
print(f"Valid samples: {len(xi_samples)}/{n_mc}")

log_xi = np.log10(xi_samples)
print(f"\nlog₁₀(ξ_eff) median: {np.median(log_xi):.2f}")
print(f"log₁₀(ξ_eff) 95% CI: [{np.percentile(log_xi, 2.5):.2f}, {np.percentile(log_xi, 97.5):.2f}]")

print(f"\n--- Component Contributions ---")
for comp in component_samples:
    arr = np.array(component_samples[comp])
    print(f"{comp:>12s}: median = {np.median(arr):.2e}, "
          f"95% CI [{np.percentile(arr, 2.5):.2e}, {np.percentile(arr, 97.5):.2e}]")

os.makedirs('outputs/figures', exist_ok=True)
os.makedirs('outputs/data', exist_ok=True)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

ax = axes[0]
ax.hist(log_xi, bins=100, density=True, color=COLORS['lignin'], alpha=0.7, edgecolor='white', linewidth=0.3)
ax.axvline(np.log10(xi_eff), color='black', linewidth=2, linestyle='--',
           label=f'Point est. = {xi_eff:.1e}')
ci = np.percentile(log_xi, [2.5, 97.5])
ax.axvline(ci[0], color=COLORS['neutral'], linewidth=1.5, linestyle=':')
ax.axvline(ci[1], color=COLORS['neutral'], linewidth=1.5, linestyle=':', label='95% CI')
ax.axvline(np.log10(product), color=COLORS['pectin'], linewidth=2, linestyle='-.',
           label=f'Claimed (30×10×8) = {product:.0f}')
ax.set_xlabel("log₁₀(ξ_eff)")
ax.set_ylabel("Density")
ax.set_title("ξ_eff Distribution (Monte Carlo, 100k samples)")
ax.legend(fontsize=8)

ax = axes[1]
components = ['Ka_polymer\nratio', 'σ ratio\n(sites)', 'Ka_site\nratio']
comp_medians = [np.median(component_samples['Ka_polymer']),
                np.median(component_samples['sigma']),
                np.median(component_samples['Ka_site'])]
comp_colors = [COLORS['cellulose'], COLORS['lignin'], COLORS['pectin']]
bars = ax.bar(range(3), [np.log10(m) for m in comp_medians], color=comp_colors, edgecolor='white')
ax.set_xticks(range(3))
ax.set_xticklabels(components)
ax.set_ylabel("log₁₀(component value)")
ax.set_title("ξ_eff Component Decomposition\n(median values)")
for i, (bar, val) in enumerate(zip(bars, comp_medians)):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
            f'{val:.1e}', ha='center', fontsize=9)

plt.tight_layout()
plt.savefig('outputs/figures/fig_xi_eff_distribution.png', dpi=300)
plt.savefig('outputs/figures/fig_xi_eff_distribution.pdf')
plt.close()
print("\nSaved: fig_xi_eff_distribution.png/pdf")

results = {
    'point_estimate': {
        'xi_eff': float(xi_eff),
        'Ka_site_ratio': float(Ka_site_ratio),
        'sigma_ratio': float(sigma_ratio),
        'Ka_polymer_ratio': float(Ka_polymer_ratio),
    },
    'claimed_decomposition': {
        'rebinding': 30,
        'local_concentration': 10,
        'cooperative': 8,
        'product': 2400,
    },
    'monte_carlo': {
        'median': float(np.median(xi_samples)),
        'mean': float(np.mean(xi_samples)),
        'ci_95': [float(np.percentile(xi_samples, 2.5)), float(np.percentile(xi_samples, 97.5))],
        'iqr': [float(np.percentile(xi_samples, 25)), float(np.percentile(xi_samples, 75))],
        'log10_median': float(np.median(log_xi)),
        'log10_ci_95': [float(np.percentile(log_xi, 2.5)), float(np.percentile(log_xi, 97.5))],
        'n_valid': len(xi_samples),
    }
}

with open('outputs/data/xi_eff_calculation.json', 'w') as f:
    json.dump(results, f, indent=2)
print("Saved: xi_eff_calculation.json")

print("\n" + "=" * 60)
print("MODULE 6 COMPLETE")
print("=" * 60)
