import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
from .data import (DFT_GAS, DFT_SMD, DIELECTRIC_PLAIN_WEAVE, DIELECTRIC_OUTLIER,
                   META_STUDIES, FIBERS)
from .style import COLORS, FRONTIERS_WIDTH_IN, DPI


def fig1_dft_binding(outdir):
    ligands = ["methanol", "phenol", "guaiacol", "galacturonic"]
    labels = ["Methanol\n(cellulose)", "Phenol\n(lignin simple)", "Guaiacol\n(lignin G-unit)", "Galacturonic\n(pectin)"]
    gas_vals = [DFT_GAS[l]["dE"] for l in ligands]
    smd_vals = [DFT_SMD[l] for l in ligands]

    bar_colors = [COLORS['cellulose'], COLORS['lignin'], COLORS['lignin'], COLORS['pectin']]
    smd_colors = [COLORS['cotton_light'], COLORS['smd'], COLORS['smd'], '#5EAE5E']

    x = np.arange(len(ligands))
    w = 0.35

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 4))
    bars1 = ax.bar(x - w/2, gas_vals, w, color=bar_colors, edgecolor='black', linewidth=0.6, label='Gas phase')
    bars2 = ax.bar(x + w/2, smd_vals, w, color=smd_colors, edgecolor='black', linewidth=0.6,
                   hatch='///', alpha=0.85, label='SMD solvation')

    for bar, val in zip(bars1, gas_vals):
        ax.text(bar.get_x() + bar.get_width()/2, val - 1.5, f'{val:.1f}',
                ha='center', va='top', fontsize=7, fontweight='bold')
    for bar, val in zip(bars2, smd_vals):
        ax.text(bar.get_x() + bar.get_width()/2, val - 1.5, f'{val:.1f}',
                ha='center', va='top', fontsize=7, fontweight='bold')

    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel(r'$\Delta E$ (kcal/mol)')
    ax.set_title('Figure 1: DFT Cu$^+$ Binding Energies — Gas Phase vs SMD Solvation', fontsize=10, fontweight='bold')
    ax.axhline(0, color='black', linewidth=0.5)
    ax.legend(loc='lower right', framealpha=0.9)

    textstr = 'Ordering preserved under solvation:\ngalacturonic > methanol > guaiacol > phenol'
    props = dict(boxstyle='round,pad=0.4', facecolor='lightyellow', edgecolor='gray', alpha=0.9)
    ax.text(0.02, 0.02, textstr, transform=ax.transAxes, fontsize=7, va='bottom', bbox=props)

    plt.tight_layout()
    fig.savefig(f'{outdir}/fig1_dft_binding_energies.png')
    fig.savefig(f'{outdir}/fig1_dft_binding_energies.pdf')
    plt.close(fig)
    print("  Fig 1: DFT binding energies saved")


def fig2_thermo_predictions(mc_results, outdir):
    fiber_order = ["cotton", "lyocell", "linen", "hemp", "jute"]
    fiber_labels = ["Cotton\n(0.3% L)", "Lyocell\n(0% L)", "Linen\n(3.5% L)", "Hemp\n(6% L)", "Jute\n(12% L)"]

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 4))
    x = np.arange(len(fiber_order))

    for i, (name, label) in enumerate(zip(fiber_order, fiber_labels)):
        s = mc_results["summary"][name]
        color = COLORS['cellulose'] if name == 'cotton' else (
            COLORS['lyocell'] if name == 'lyocell' else COLORS['lignin'])

        ax.errorbar(i, s["median"], yerr=[[s["median"] - s["ci_low"]], [s["ci_high"] - s["median"]]],
                     fmt='o', color=color, markersize=8, capsize=5, capthick=1.5, linewidth=1.5,
                     label='Model prediction (MC)' if i == 0 else None, zorder=3)

        obs = s["obs_retention"]
        if obs is not None:
            ax.plot(i, obs, 'D', color=COLORS['highlight'], markersize=9, markeredgecolor='black',
                    markeredgewidth=0.8, zorder=4,
                    label='Observed retention' if i == 0 else None)
        else:
            ax.annotate('No published\nwash data', xy=(i, s["median"]),
                        xytext=(i + 0.35, s["median"] - 8),
                        fontsize=6.5, color='gray', fontstyle='italic',
                        arrowprops=dict(arrowstyle='->', color='gray', lw=0.8))

    ax.set_xticks(x)
    ax.set_xticklabels(fiber_labels)
    ax.set_ylabel('Cu Retention after 20 Wash Cycles (%)')
    ax.set_title('Figure 2: Thermodynamic Model Predictions vs Observed Retention', fontsize=10, fontweight='bold')
    ax.legend(loc='lower right', framealpha=0.9)
    ax.set_ylim(0, 105)

    plt.tight_layout()
    fig.savefig(f'{outdir}/fig2_thermodynamic_predictions.png')
    fig.savefig(f'{outdir}/fig2_thermodynamic_predictions.pdf')
    plt.close(fig)
    print("  Fig 2: Thermodynamic predictions saved")


def fig3_meta_analysis(stats_results, outdir):
    natural = [s for s in META_STUDIES if s["substrate"] != "lyocell"]
    lyocell_study = [s for s in META_STUDIES if s["substrate"] == "lyocell"][0]

    gc = stats_results["group_comparison"]
    sc = stats_results["spearman"]

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 4.5))

    for s in natural:
        if s["substrate"] == "cotton":
            color, marker = COLORS['cellulose'], 'o'
        else:
            color, marker = COLORS['lignin'], 's'
        ax.plot(s["lignin_pct"], s["retention"], marker, color=color, markersize=10,
                markeredgecolor='black', markeredgewidth=0.6, zorder=3)
        offset_x = 0.3 if s["lignin_pct"] < 5 else -0.3
        ha = 'left' if s["lignin_pct"] < 5 else 'right'
        ax.annotate(s["ref"], (s["lignin_pct"], s["retention"]),
                    xytext=(offset_x, 5), textcoords='offset points',
                    fontsize=6.5, ha=ha, color='gray')

    ax.plot(lyocell_study["lignin_pct"], lyocell_study["retention"], 'D',
            color=COLORS['lyocell'], markersize=10, markeredgecolor='black',
            markeredgewidth=0.8, markerfacecolor='none', linewidth=2, zorder=3)
    ax.annotate('Lyocell: 0% lignin\nHigh site density\n(low crystallinity)',
                xy=(lyocell_study["lignin_pct"], lyocell_study["retention"]),
                xytext=(2.5, lyocell_study["retention"] + 3),
                fontsize=7, color=COLORS['lyocell'], fontstyle='italic',
                arrowprops=dict(arrowstyle='->', color=COLORS['lyocell'], lw=1.2))

    ax.axhline(gc["cotton_mean"], color=COLORS['cellulose'], linestyle='--', linewidth=1, alpha=0.7)
    ax.text(12.5, gc["cotton_mean"] - 2, f'Cotton mean: {gc["cotton_mean"]:.1f}%',
            fontsize=7, color=COLORS['cellulose'], ha='right')

    ax.axhline(gc["highlignin_mean"], color=COLORS['lignin'], linestyle='--', linewidth=1, alpha=0.7)
    ax.text(12.5, gc["highlignin_mean"] + 1.5, f'High-lignin mean: {gc["highlignin_mean"]:.1f}%',
            fontsize=7, color=COLORS['lignin'], ha='right')

    textstr = (f'Spearman $\\rho$ = {sc["spearman_rho"]:.3f}\n'
               f'p = {sc["spearman_p"]:.3f} (n = 5)\n'
               f"Cohen's d = {gc['cohens_d']:.2f}")
    props = dict(boxstyle='round,pad=0.4', facecolor='lightyellow', edgecolor='gray', alpha=0.9)
    ax.text(0.98, 0.05, textstr, transform=ax.transAxes, fontsize=8, va='bottom', ha='right', bbox=props)

    cotton_patch = plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=COLORS['cellulose'],
                               markersize=8, markeredgecolor='black', label='Cotton')
    hl_patch = plt.Line2D([0], [0], marker='s', color='w', markerfacecolor=COLORS['lignin'],
                           markersize=8, markeredgecolor='black', label='High-lignin (linen/jute)')
    lyc_patch = plt.Line2D([0], [0], marker='D', color='w', markerfacecolor='none',
                            markersize=8, markeredgecolor=COLORS['lyocell'],
                            markeredgewidth=2, label='Lyocell (excluded from corr.)')
    ax.legend(handles=[cotton_patch, hl_patch, lyc_patch], loc='upper left', framealpha=0.9)

    ax.set_xlabel('Lignin Content (%)')
    ax.set_ylabel('Cu Retention after Washing (%)')
    ax.set_title('Figure 3: Meta-Analysis — Lignin Content vs Cu Retention', fontsize=10, fontweight='bold')
    ax.set_xlim(-1, 14)
    ax.set_ylim(30, 100)

    plt.tight_layout()
    fig.savefig(f'{outdir}/fig3_meta_analysis_scatter.png')
    fig.savefig(f'{outdir}/fig3_meta_analysis_scatter.pdf')
    plt.close(fig)
    print("  Fig 3: Meta-analysis scatter saved")


def fig4_dielectric(dielectric_results, outdir):
    dr = dielectric_results

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 4.5))

    ax.fill_between(dr["x_pred"], dr["y_pred"] - dr["pred_band"], dr["y_pred"] + dr["pred_band"],
                     alpha=0.15, color=COLORS['cellulose'], label='95% prediction interval')
    ax.fill_between(dr["x_pred"], dr["y_pred"] - dr["conf_band"], dr["y_pred"] + dr["conf_band"],
                     alpha=0.3, color=COLORS['cellulose'], label='95% confidence interval')
    ax.plot(dr["x_pred"], dr["y_pred"], '-', color=COLORS['cellulose'], linewidth=1.5, label='Linear fit')

    for d in DIELECTRIC_PLAIN_WEAVE:
        ax.plot(d["lignin_pct"], d["epsilon_r"], 'o', color=COLORS['cellulose'], markersize=10,
                markeredgecolor='black', markeredgewidth=0.6, zorder=4)
        ax.annotate(f'{d["fiber"]} ({d["lignin_pct"]}%)',
                    (d["lignin_pct"], d["epsilon_r"]),
                    xytext=(8, 5), textcoords='offset points', fontsize=7)

    ax.plot(DIELECTRIC_OUTLIER["lignin_pct"], DIELECTRIC_OUTLIER["epsilon_r"], 'x',
            color=COLORS['highlight'], markersize=12, markeredgewidth=2.5, zorder=4)
    ax.annotate(f'Jute (12%, twill weave)\n$\\epsilon_r$ = {DIELECTRIC_OUTLIER["epsilon_r"]}',
                (DIELECTRIC_OUTLIER["lignin_pct"], DIELECTRIC_OUTLIER["epsilon_r"]),
                xytext=(-60, 20), textcoords='offset points', fontsize=7, color=COLORS['highlight'],
                arrowprops=dict(arrowstyle='->', color=COLORS['highlight'], lw=1))

    ax.plot(DIELECTRIC_OUTLIER["lignin_pct"], dr["jute_predicted"], '^',
            color=COLORS['pectin'], markersize=10, markeredgecolor='black',
            markeredgewidth=0.6, zorder=4)
    ax.annotate(f'Jute predicted: {dr["jute_predicted"]:.1f}',
                (DIELECTRIC_OUTLIER["lignin_pct"], dr["jute_predicted"]),
                xytext=(8, -10), textcoords='offset points', fontsize=7, color=COLORS['pectin'])

    eq_str = f'$\\epsilon_r$ = {dr["slope"]:.2f} $\\times$ L% + {dr["intercept"]:.2f}'
    stat_str = f'r = {dr["dielectric_r"]:.3f}, R$^2$ = {dr["dielectric_r2"]:.3f}, p = {dr["dielectric_p"]:.3f}'
    props = dict(boxstyle='round,pad=0.4', facecolor='lightyellow', edgecolor='gray', alpha=0.9)
    ax.text(0.02, 0.95, f'{eq_str}\n{stat_str}', transform=ax.transAxes, fontsize=8,
            va='top', bbox=props)

    ax.set_xlabel('Lignin Content (%)')
    ax.set_ylabel('Dielectric Permittivity $\\epsilon_r$ (50 Hz)')
    ax.set_title('Figure 4: Dielectric Permittivity vs Lignin Content', fontsize=10, fontweight='bold')
    ax.legend(loc='lower right', framealpha=0.9, fontsize=7)

    plt.tight_layout()
    fig.savefig(f'{outdir}/fig4_dielectric_regression.png')
    fig.savefig(f'{outdir}/fig4_dielectric_regression.pdf')
    plt.close(fig)
    print("  Fig 4: Dielectric regression saved")


def fig5_schematic(outdir):
    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')

    def add_box(ax, x, y, w, h, text, facecolor, edgecolor='black', fontsize=8, title=None, title_size=11):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15",
                              facecolor=facecolor, edgecolor=edgecolor, linewidth=1.5)
        ax.add_patch(box)
        if title:
            ax.text(x + w/2, y + h - 0.3, title, ha='center', va='top',
                    fontsize=title_size, fontweight='bold')
            ax.text(x + w/2, y + h/2 - 0.15, text, ha='center', va='center',
                    fontsize=fontsize, linespacing=1.4)
        else:
            ax.text(x + w/2, y + h/2, text, ha='center', va='center',
                    fontsize=fontsize, linespacing=1.4)

    add_box(ax, 0.3, 7.5, 4.0, 2.2, 
            'Per-site $K_a$: STRONG\n($\\Delta E$ = $-$45 kcal/mol)\n\nSite density: HIGH\n($\\sigma$ = 6.5 mmol/g)',
            '#D6EAF8', title='CELLULOSE', title_size=10)

    add_box(ax, 5.7, 7.5, 4.0, 2.2,
            'Per-site $K_a$: WEAK\n($\\Delta E$ = $-$20 kcal/mol)\n\nSite density: LOW\n($\\sigma$ = 0.21 mmol/g)',
            '#FADBD8', title='LIGNIN', title_size=10)

    add_box(ax, 2.0, 4.5, 6.0, 1.8,
            'Lignin outperforms cellulose in Cu retention\ndespite weaker per-site binding AND fewer sites',
            '#FEF9E7', edgecolor='#D4AC0D', title='PARADOX', title_size=11)

    add_box(ax, 1.0, 0.8, 8.0, 2.8,
            '\n$\\xi_{eff} \\approx 2.4 \\times 10^3$\n\n'
            '\u2460 Rebinding probability (~30\u00d7)    '
            '\u2461 Local concentration (~10\u00d7)    '
            '\u2462 Cooperativity (~8\u00d7)\n\n'
            '+ $\\pi$-coordination unavailable to cellulose',
            '#D5F5E3', edgecolor='#27AE60', title='RESOLUTION: Multivalency Enhancement', title_size=10)

    ax.annotate('', xy=(3.5, 6.5), xytext=(2.3, 7.5),
                arrowprops=dict(arrowstyle='->', lw=2, color='#5B5B5B'))
    ax.annotate('', xy=(6.5, 6.5), xytext=(7.7, 7.5),
                arrowprops=dict(arrowstyle='->', lw=2, color='#5B5B5B'))

    ax.annotate('', xy=(5.0, 3.7), xytext=(5.0, 4.5),
                arrowprops=dict(arrowstyle='->', lw=2.5, color='#27AE60'))

    ax.set_title('Figure 5: The Multivalency Paradox — Conceptual Schematic',
                  fontsize=10, fontweight='bold', pad=10)

    plt.tight_layout()
    fig.savefig(f'{outdir}/fig5_multivalency_schematic.png')
    fig.savefig(f'{outdir}/fig5_multivalency_schematic.pdf')
    plt.close(fig)
    print("  Fig 5: Multivalency schematic saved")


def generate_main_figures(stats_results, mc_results, outdir):
    print("\n--- Generating Main Figures ---")
    fig1_dft_binding(outdir)
    fig2_thermo_predictions(mc_results, outdir)
    fig3_meta_analysis(stats_results, outdir)
    fig4_dielectric(stats_results["dielectric"], outdir)
    fig5_schematic(outdir)
    print("  All 5 main figures generated (PNG + PDF)")
