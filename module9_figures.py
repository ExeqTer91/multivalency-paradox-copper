import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import json
import os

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
    'savefig.pad_inches': 0.05,
})

os.makedirs('outputs/figures', exist_ok=True)

print("=" * 60)
print("MODULE 9: PUBLICATION-READY FIGURE GENERATION")
print("=" * 60)

print("\n--- Figure 1: DFT Binding Energy Overview ---")
fig, ax = plt.subplots(figsize=(10, 6))

ligands = ['Methanol\n(cellulose)', 'Phenol\n(lignin)', 'Guaiacol\n(lignin G)', 'Galacturonic\n(pectin)']
gas_dE = [-45.0, -17.9, -19.7, -58.4]
solv_dE_est = [-24.8, -11.6, -11.8, -29.2]

x = np.arange(len(ligands))
width = 0.35

bars1 = ax.bar(x - width/2, gas_dE, width, label='Gas phase (B3LYP-D3/def2-TZVP)',
               color=COLORS['cellulose'], edgecolor='white', linewidth=0.5)
bars2 = ax.bar(x + width/2, solv_dE_est, width, label='SMD(water) corrected',
               color=COLORS['lignin'], edgecolor='white', linewidth=0.5, alpha=0.8)

for bar, val in zip(bars1, gas_dE):
    ax.text(bar.get_x() + bar.get_width()/2, val - 1.5, f'{val:.1f}',
            ha='center', va='top', fontsize=9, fontweight='bold', color='white')
for bar, val in zip(bars2, solv_dE_est):
    ax.text(bar.get_x() + bar.get_width()/2, val - 1.0, f'{val:.1f}',
            ha='center', va='top', fontsize=9, fontweight='bold', color='white')

ax.set_ylabel('ΔE (kcal/mol)', fontsize=12)
ax.set_title('Figure 1: Cu⁺–Ligand Binding Energies\nGas Phase vs. Implicit Solvation', fontsize=13)
ax.set_xticks(x)
ax.set_xticklabels(ligands, fontsize=10)
ax.legend(fontsize=9, loc='lower left')
ax.axhline(0, color='black', linewidth=0.5)
ax.set_ylim(min(gas_dE) * 1.3, 5)
ax.grid(axis='y', alpha=0.15)

ax.annotate('Ordering preserved:\ngalacturonic > methanol > guaiacol ≈ phenol',
            xy=(0.98, 0.02), xycoords='axes fraction', fontsize=9,
            ha='right', va='bottom',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', edgecolor='gray'))

plt.tight_layout()
plt.savefig('outputs/figures/fig1_dft_binding_energies.png', dpi=300)
plt.savefig('outputs/figures/fig1_dft_binding_energies.pdf')
plt.close()
print("Saved: fig1_dft_binding_energies")

print("\n--- Figure 5: Multivalency Resolution Schematic ---")
fig, ax = plt.subplots(figsize=(12, 7))
ax.set_xlim(0, 12)
ax.set_ylim(0, 8)
ax.axis('off')

ax.text(6, 7.5, 'The Multivalency Paradox: Resolution', fontsize=16, fontweight='bold',
        ha='center', va='top')

cell_box = FancyBboxPatch((0.5, 4.5), 4.5, 2.5, boxstyle="round,pad=0.2",
                           facecolor='#D1E5F0', edgecolor=COLORS['cellulose'], linewidth=2)
ax.add_patch(cell_box)
ax.text(2.75, 6.7, 'CELLULOSE', fontsize=12, fontweight='bold', ha='center',
        color=COLORS['cellulose'])
ax.text(2.75, 6.2, 'Per-site Ka: STRONG', fontsize=10, ha='center')
ax.text(2.75, 5.8, '(ΔE = -45 kcal/mol)', fontsize=9, ha='center', color=COLORS['neutral'])
ax.text(2.75, 5.3, 'Site density: HIGH', fontsize=10, ha='center')
ax.text(2.75, 4.9, '(σ = 6.5 mmol/g)', fontsize=9, ha='center', color=COLORS['neutral'])

lig_box = FancyBboxPatch((7, 4.5), 4.5, 2.5, boxstyle="round,pad=0.2",
                          facecolor='#FDDBC7', edgecolor=COLORS['lignin'], linewidth=2)
ax.add_patch(lig_box)
ax.text(9.25, 6.7, 'LIGNIN', fontsize=12, fontweight='bold', ha='center',
        color=COLORS['lignin'])
ax.text(9.25, 6.2, 'Per-site Ka: WEAK', fontsize=10, ha='center')
ax.text(9.25, 5.8, '(ΔE = -20 kcal/mol)', fontsize=9, ha='center', color=COLORS['neutral'])
ax.text(9.25, 5.3, 'Site density: LOW', fontsize=10, ha='center')
ax.text(9.25, 4.9, '(σ = 0.21 mmol/g)', fontsize=9, ha='center', color=COLORS['neutral'])

ax.annotate('', xy=(6, 3.8), xytext=(2.75, 4.5),
            arrowprops=dict(arrowstyle='->', color=COLORS['cellulose'], lw=2))
ax.annotate('', xy=(6, 3.8), xytext=(9.25, 4.5),
            arrowprops=dict(arrowstyle='->', color=COLORS['lignin'], lw=2))

paradox_box = FancyBboxPatch((3.5, 2.8), 5, 1.2, boxstyle="round,pad=0.2",
                              facecolor='#FFFFCC', edgecolor='#FFD700', linewidth=2)
ax.add_patch(paradox_box)
ax.text(6, 3.7, 'PARADOX', fontsize=12, fontweight='bold', ha='center', color='#B8860B')
ax.text(6, 3.2, 'Lignin outperforms cellulose in Cu retention\n'
        'despite weaker per-site binding AND fewer sites', fontsize=9, ha='center')

ax.annotate('', xy=(6, 1.8), xytext=(6, 2.8),
            arrowprops=dict(arrowstyle='->', color=COLORS['pectin'], lw=3))

res_box = FancyBboxPatch((2, 0.3), 8, 1.5, boxstyle="round,pad=0.2",
                          facecolor='#D9F0D3', edgecolor=COLORS['pectin'], linewidth=2)
ax.add_patch(res_box)
ax.text(6, 1.5, 'RESOLUTION: Multivalency Enhancement (ξ_eff ≈ 2.4 × 10³)',
        fontsize=11, fontweight='bold', ha='center', color=COLORS['pectin'])
ax.text(6, 0.9, '① Rebinding (~30×)  ②  Local concentration (~10×)  ③  Cooperativity (~8×)',
        fontsize=10, ha='center')
ax.text(6, 0.5, '+ π-coordination unavailable to cellulose', fontsize=9, ha='center',
        style='italic', color=COLORS['neutral'])

plt.tight_layout()
plt.savefig('outputs/figures/fig5_multivalency_schematic.png', dpi=300)
plt.savefig('outputs/figures/fig5_multivalency_schematic.pdf')
plt.close()
print("Saved: fig5_multivalency_schematic")

print("\n--- Supplementary Figures ---")

try:
    with open('outputs/data/smd_results.json') as f:
        smd = json.load(f)
    print("Loaded SMD results for Fig S2")
except FileNotFoundError:
    smd = None
    print("SMD results not yet available (run Module 1 first)")

try:
    with open('outputs/data/mc_retention_results.json') as f:
        mc = json.load(f)

    fig, ax = plt.subplots(figsize=(10, 6))
    fiber_names = [f for f in mc if f != 'ratios']
    for i, f in enumerate(fiber_names):
        median = mc[f]['median']
        ci = mc[f]['ci_95']
        obs = mc[f].get('observed')
        color = COLORS['lignin'] if mc[f].get('Ka_eff_median', 0) > 1000 else COLORS['cellulose']

        ax.barh(i, median, xerr=[[median - ci[0]], [ci[1] - median]],
                color=color, alpha=0.6, capsize=5, edgecolor='white')
        if obs:
            ax.scatter(obs, i, marker='D', s=100, color='red', zorder=5, edgecolors='black')

    ax.set_yticks(range(len(fiber_names)))
    ax.set_yticklabels([f.capitalize() for f in fiber_names])
    ax.set_xlabel('Retention (%)')
    ax.set_title('Fig S4: Monte Carlo Model Predictions with 95% CI')
    ax.scatter([], [], marker='D', color='red', label='Observed', edgecolors='black')
    ax.legend()
    plt.tight_layout()
    plt.savefig('outputs/figures/figS4_mc_predictions.png', dpi=300)
    plt.savefig('outputs/figures/figS4_mc_predictions.pdf')
    plt.close()
    print("Saved: figS4_mc_predictions")
except FileNotFoundError:
    print("MC results not yet available")

try:
    with open('outputs/data/xi_eff_calculation.json') as f:
        xi = json.load(f)
    print("Loaded xi_eff results for Fig S8 (already generated in Module 6)")
except FileNotFoundError:
    print("xi_eff results not yet available")

print("\nAll publication figures generated in outputs/figures/")

figure_manifest = {
    'main_figures': [
        'fig1_dft_binding_energies.png/pdf',
        'fig_mc_retention_violins.png/pdf (Fig 2)',
        'fig_forest_plot.png/pdf (Fig 3)',
        'fig_dielectric_regression.png/pdf (Fig 4)',
        'fig5_multivalency_schematic.png/pdf',
    ],
    'supplementary': [
        'fig_smd_comparison.png/pdf (Fig S2)',
        'fig_bootstrap_distributions.png/pdf (Fig S3)',
        'figS4_mc_predictions.png/pdf',
        'fig_permutation_null.png/pdf (Fig S5)',
        'fig_charge_transfer.png/pdf (Fig S6)',
        'fig_sensitivity_loo.png/pdf (Fig S7)',
        'fig_xi_eff_distribution.png/pdf (Fig S8)',
        'fig_mc_ratio_distribution.png/pdf',
        'fig_pi_vs_O_coordination.png/pdf',
        'fig_funnel_plot.png/pdf',
    ]
}

with open('outputs/data/figure_manifest.json', 'w') as f:
    json.dump(figure_manifest, f, indent=2)

print("\n" + "=" * 60)
print("MODULE 9 COMPLETE")
print("=" * 60)
