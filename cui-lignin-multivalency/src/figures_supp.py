import matplotlib.pyplot as plt
import numpy as np
from .data import (DFT_GAS, DFT_SMD, DFT_PI, CHARGE_TRANSFER, CU_O_DISTANCES,
                   META_STUDIES, DIELECTRIC_PLAIN_WEAVE, DIELECTRIC_OUTLIER, FIBERS)
from .style import COLORS, FRONTIERS_WIDTH_IN, FRONTIERS_HALF_IN


def figS1_geometries(outdir):
    ligands = ["methanol", "phenol", "guaiacol", "galacturonic"]
    titles = ["(a) Cu\u207a\u2013Methanol", "(b) Cu\u207a\u2013Phenol",
              "(c) Cu\u207a\u2013Guaiacol", "(d) Cu\u207a\u2013Galacturonic acid"]

    atom_layouts = {
        "methanol": [
            ("C", 0.3, 0.55, 0.18, '#404040'),
            ("O", 0.5, 0.55, 0.18, '#CC0000'),
            ("Cu", 0.73, 0.55, 0.20, '#B87333'),
            ("H", 0.15, 0.65, 0.10, '#FFFFFF'),
            ("H", 0.15, 0.45, 0.10, '#FFFFFF'),
            ("H", 0.3, 0.75, 0.10, '#FFFFFF'),
            ("H", 0.5, 0.38, 0.10, '#FFFFFF'),
        ],
        "phenol": [
            ("C", 0.25, 0.55, 0.12, '#404040'),
            ("C", 0.20, 0.68, 0.12, '#404040'),
            ("C", 0.30, 0.78, 0.12, '#404040'),
            ("C", 0.45, 0.75, 0.12, '#404040'),
            ("C", 0.50, 0.62, 0.12, '#404040'),
            ("C", 0.40, 0.50, 0.12, '#404040'),
            ("O", 0.60, 0.55, 0.14, '#CC0000'),
            ("Cu", 0.78, 0.55, 0.16, '#B87333'),
        ],
        "guaiacol": [
            ("C", 0.20, 0.55, 0.11, '#404040'),
            ("C", 0.15, 0.68, 0.11, '#404040'),
            ("C", 0.25, 0.78, 0.11, '#404040'),
            ("C", 0.40, 0.75, 0.11, '#404040'),
            ("C", 0.45, 0.62, 0.11, '#404040'),
            ("C", 0.35, 0.50, 0.11, '#404040'),
            ("O", 0.55, 0.55, 0.13, '#CC0000'),
            ("O", 0.55, 0.75, 0.13, '#CC0000'),
            ("C", 0.68, 0.78, 0.11, '#404040'),
            ("Cu", 0.73, 0.50, 0.15, '#B87333'),
        ],
        "galacturonic": [
            ("C", 0.15, 0.50, 0.10, '#404040'),
            ("C", 0.25, 0.60, 0.10, '#404040'),
            ("C", 0.35, 0.50, 0.10, '#404040'),
            ("C", 0.45, 0.60, 0.10, '#404040'),
            ("C", 0.55, 0.50, 0.10, '#404040'),
            ("O", 0.25, 0.42, 0.12, '#CC0000'),
            ("O", 0.55, 0.65, 0.12, '#CC0000'),
            ("O", 0.65, 0.42, 0.12, '#CC0000'),
            ("Cu", 0.78, 0.55, 0.15, '#B87333'),
        ],
    }

    bonds = {
        "methanol": [(0, 1), (1, 2)],
        "phenol": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (4, 6), (6, 7)],
        "guaiacol": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (4, 6), (3, 7), (7, 8), (6, 9)],
        "galacturonic": [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (4, 6), (4, 7), (7, 8)],
    }

    coord_bonds = {
        "methanol": [(1, 2)],
        "phenol": [(6, 7)],
        "guaiacol": [(6, 9)],
        "galacturonic": [(7, 8)],
    }

    fig, axes = plt.subplots(2, 2, figsize=(FRONTIERS_WIDTH_IN, FRONTIERS_WIDTH_IN))

    for idx, (lig, title) in enumerate(zip(ligands, titles)):
        ax = axes[idx // 2][idx % 2]
        ax.set_xlim(0, 1)
        ax.set_ylim(0.3, 0.9)
        ax.set_aspect('equal')
        ax.axis('off')

        atoms = atom_layouts[lig]

        for i, j in bonds[lig]:
            if (i, j) not in coord_bonds[lig]:
                a1, a2 = atoms[i], atoms[j]
                ax.plot([a1[1], a2[1]], [a1[2], a2[2]], '-', color='#666666', linewidth=2, zorder=1)

        for i, j in coord_bonds[lig]:
            a1, a2 = atoms[i], atoms[j]
            ax.plot([a1[1], a2[1]], [a1[2], a2[2]], '--', color='#E67E22', linewidth=2.5, zorder=1)

        for label, x, y, r, color in atoms:
            circle = plt.Circle((x, y), r * 0.12, color=color, ec='black', linewidth=0.8, zorder=2)
            ax.add_patch(circle)
            fontcolor = 'white' if label in ('C', 'Cu') else 'black'
            fontsize = 7 if label != 'H' else 5
            ax.text(x, y, label, ha='center', va='center', fontsize=fontsize,
                    fontweight='bold', color=fontcolor, zorder=3)

        dE = DFT_GAS[lig]["dE"]
        dist = CU_O_DISTANCES[lig]
        ax.set_title(f'{title}\n$\\Delta E$ = {dE:.1f} kcal/mol, Cu\u2013O = {dist:.2f} \u00c5',
                      fontsize=8, fontweight='bold')

    legend_items = [
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#B87333', markersize=8, label='Cu'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#CC0000', markersize=8, label='O'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#404040', markersize=8, label='C'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#FFFFFF', markeredgecolor='black', markersize=6, label='H'),
        plt.Line2D([0], [0], linestyle='--', color='#E67E22', linewidth=2, label='Cu\u2013O coord. bond'),
    ]
    fig.legend(handles=legend_items, loc='lower center', ncol=5, fontsize=7, framealpha=0.9)
    fig.suptitle('Figure S1: Optimized Molecular Geometries (Schematic)', fontsize=10, fontweight='bold', y=1.02)
    plt.tight_layout(rect=[0, 0.05, 1, 1])
    fig.savefig(f'{outdir}/figS1_optimized_geometries.png')
    plt.close(fig)
    print("  Fig S1: Optimized geometries saved")


def figS2_smd_comparison(outdir):
    ligands = ["methanol", "phenol", "guaiacol", "galacturonic"]
    labels = ["Methanol", "Phenol", "Guaiacol", "Galacturonic"]
    gas = [DFT_GAS[l]["dE"] for l in ligands]
    smd = [DFT_SMD[l] for l in ligands]
    bar_colors = [COLORS['cellulose'], COLORS['lignin'], COLORS['lignin'], COLORS['pectin']]
    smd_colors = [COLORS['cotton_light'], COLORS['smd'], COLORS['smd'], '#5EAE5E']

    x = np.arange(len(ligands))
    w = 0.35
    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 4))
    ax.bar(x - w/2, gas, w, color=bar_colors, edgecolor='black', linewidth=0.6, label='Gas phase')
    ax.bar(x + w/2, smd, w, color=smd_colors, edgecolor='black', linewidth=0.6, hatch='///', alpha=0.85, label='SMD solvation')

    for i in range(len(ligands)):
        ax.text(x[i] - w/2, gas[i] - 1, f'{gas[i]:.1f}', ha='center', va='top', fontsize=7)
        ax.text(x[i] + w/2, smd[i] - 1, f'{smd[i]:.1f}', ha='center', va='top', fontsize=7)

    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel(r'$\Delta E$ (kcal/mol)')
    ax.axhline(0, color='black', linewidth=0.5)
    ax.legend(loc='lower right')
    ax.set_title('Figure S2: Gas Phase vs SMD Solvation Comparison\n'
                  'Robustness check: ordering galacturonic > methanol > guaiacol > phenol preserved',
                  fontsize=9, fontweight='bold')
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS2_smd_solvation_comparison.png')
    plt.close(fig)
    print("  Fig S2: SMD solvation comparison saved")


def figS3_pi_coordination(outdir):
    labels = ['Phenol\nO-coord', 'Phenol\n$\\pi$-coord', 'Guaiacol\nO-coord',
              'Guaiacol\n$\\pi$-coord', 'Methanol\nO-coord']
    values = [DFT_GAS["phenol"]["dE"], DFT_PI["phenol"],
              DFT_GAS["guaiacol"]["dE"], DFT_PI["guaiacol"],
              DFT_GAS["methanol"]["dE"]]
    colors = [COLORS['lignin'], COLORS['pi_coord'], COLORS['lignin'],
              COLORS['pi_coord'], COLORS['cellulose']]

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 4))
    x = np.arange(len(labels))
    bars = ax.bar(x, values, color=colors, edgecolor='black', linewidth=0.6)
    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width()/2, val - 1.5, f'{val:.1f}',
                ha='center', va='top', fontsize=7, fontweight='bold')

    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel(r'$\Delta E$ (kcal/mol)')
    ax.axhline(0, color='black', linewidth=0.5)
    ax.set_title('Figure S3: O-Coordination vs $\\pi$-Coordination\n'
                  'Robustness check: $\\pi$-binding dissolves the per-site paradox',
                  fontsize=9, fontweight='bold')

    props = dict(boxstyle='round,pad=0.4', facecolor='lightyellow', edgecolor='gray', alpha=0.9)
    ax.text(0.02, 0.02, 'Including $\\pi$-coordination dissolves\nthe per-site paradox',
            transform=ax.transAxes, fontsize=7, va='bottom', bbox=props)

    legend_items = [
        plt.Line2D([0], [0], color=COLORS['lignin'], linewidth=8, label='Lignin O-coord'),
        plt.Line2D([0], [0], color=COLORS['pi_coord'], linewidth=8, label='Lignin $\\pi$-coord'),
        plt.Line2D([0], [0], color=COLORS['cellulose'], linewidth=8, label='Cellulose O-coord'),
    ]
    ax.legend(handles=legend_items, loc='lower right', fontsize=7)
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS3_pi_vs_O_coordination.png')
    plt.close(fig)
    print("  Fig S3: Pi vs O coordination saved")


def figS4_mc_predictions(mc_results, outdir):
    fiber_order = ["cotton", "lyocell", "linen", "hemp", "jute"]
    fiber_labels = ["Cotton (0.3%)", "Lyocell (0%)", "Linen (3.5%)", "Hemp (6%)", "Jute (12%)"]

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 4))
    y_pos = np.arange(len(fiber_order))

    for i, (name, label) in enumerate(zip(fiber_order, fiber_labels)):
        s = mc_results["summary"][name]
        color = COLORS['cellulose'] if name == 'cotton' else (
            COLORS['lyocell'] if name == 'lyocell' else COLORS['lignin'])

        ax.barh(i, s["ci_high"] - s["ci_low"], left=s["ci_low"], height=0.5,
                color=color, alpha=0.4, edgecolor=color, linewidth=0.8)
        ax.plot(s["median"], i, '|', color=color, markersize=15, markeredgewidth=2.5, zorder=3)

        obs = s["obs_retention"]
        if obs is not None:
            ax.plot(obs, i, 'D', color=COLORS['highlight'], markersize=8,
                    markeredgecolor='black', markeredgewidth=0.6, zorder=4)
        else:
            ax.text(s["ci_high"] + 1, i, 'No published data', fontsize=6.5, va='center',
                    color='gray', fontstyle='italic')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(fiber_labels)
    ax.set_xlabel('Cu Retention after 20 Wash Cycles (%)')
    ax.set_title('Figure S4: Monte Carlo Thermodynamic Predictions (95% CI)',
                  fontsize=9, fontweight='bold')

    mc_legend = [
        plt.Line2D([0], [0], color='gray', linewidth=8, alpha=0.4, label='95% CI (MC)'),
        plt.Line2D([0], [0], color='gray', marker='|', markersize=10, linewidth=0, label='Median prediction'),
        plt.Line2D([0], [0], color=COLORS['highlight'], marker='D', markersize=7, linewidth=0,
                    markeredgecolor='black', label='Observed'),
    ]
    ax.legend(handles=mc_legend, loc='lower right', fontsize=7)
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS4_mc_predictions.png')
    plt.close(fig)
    print("  Fig S4: MC predictions saved")


def figS5_forest_plot(outdir):
    studies = META_STUDIES.copy()
    se_assumed = 5.0

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 3.5))
    y_pos = np.arange(len(studies))

    for i, s in enumerate(studies):
        if s["substrate"] == "cotton":
            color = COLORS['cellulose']
        elif s["substrate"] == "lyocell":
            color = COLORS['lyocell']
        else:
            color = COLORS['lignin']

        ax.errorbar(s["retention"], i, xerr=se_assumed, fmt='s', color=color,
                     markersize=8, capsize=4, capthick=1.2, linewidth=1.2, zorder=3)

    labels = [f'{s["ref"]} ({s["substrate"]})' for s in studies]
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=7)
    ax.set_xlabel('Cu Retention after Washing (%)')

    cotton_mean = np.mean([s["retention"] for s in studies if s["substrate"] == "cotton"])
    hl_mean = np.mean([s["retention"] for s in studies if s["substrate"] in ("linen", "jute")])
    ax.axvline(cotton_mean, color=COLORS['cellulose'], linestyle='--', linewidth=1, alpha=0.7,
               label=f'Cotton mean: {cotton_mean:.1f}%')
    ax.axvline(hl_mean, color=COLORS['lignin'], linestyle='--', linewidth=1, alpha=0.7,
               label=f'High-lignin mean: {hl_mean:.1f}%')

    ax.legend(loc='lower right', fontsize=7)
    ax.set_title('Figure S5: Forest Plot \u2014 Wash Durability by Study\n(SE = \u00b15% assumed, illustrative)',
                  fontsize=9, fontweight='bold')
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS5_forest_plot.png')
    plt.close(fig)
    print("  Fig S5: Forest plot saved")


def figS7_permutation(perm_results, outdir):
    diffs = sorted(perm_results["all_diffs"])
    obs = perm_results["obs_diff"]

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 3.5))
    x = np.arange(len(diffs))
    colors_bar = [COLORS['highlight'] if d >= obs - 0.01 else COLORS['neutral'] for d in diffs]
    ax.bar(x, diffs, color=colors_bar, edgecolor='black', linewidth=0.5)
    ax.axhline(obs, color=COLORS['highlight'], linestyle='--', linewidth=1.5,
               label=f'Observed diff = {obs:.1f}%')

    for i, d in enumerate(diffs):
        ax.text(i, d + 0.5 if d >= 0 else d - 2, f'{d:.1f}', ha='center', fontsize=6, rotation=90)

    ax.set_xlabel('Permutation (sorted)')
    ax.set_ylabel('Mean Difference (%)')
    ax.set_title(f'Figure S7: Exact Permutation Test (all {len(diffs)} allocations)\n'
                  f'p = {perm_results["count_ge"]}/{perm_results["n_permutations"]} = {perm_results["perm_p"]:.2f}',
                  fontsize=9, fontweight='bold')
    ax.legend(loc='upper left', fontsize=7)
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS7_permutation_null.png')
    plt.close(fig)
    print("  Fig S7: Permutation test saved")


def figS8_bootstrap(boot_results, stats_results, outdir):
    gc = stats_results["group_comparison"]
    sc = stats_results["spearman"]

    fig, axes = plt.subplots(1, 3, figsize=(FRONTIERS_WIDTH_IN, 3))

    ax = axes[0]
    ax.hist(boot_results["boot_d"], bins=80, color=COLORS['cellulose'], alpha=0.7, edgecolor='black', linewidth=0.3)
    ax.axvline(gc["cohens_d"], color=COLORS['highlight'], linestyle='--', linewidth=1.5, label=f'd = {gc["cohens_d"]:.2f}')
    ax.axvline(boot_results["d_ci"][0], color='gray', linestyle=':', linewidth=1)
    ax.axvline(boot_results["d_ci"][1], color='gray', linestyle=':', linewidth=1)
    ax.set_xlabel("Cohen's d")
    ax.set_ylabel('Count')
    ax.set_title("Cohen's d", fontsize=8, fontweight='bold')
    ax.legend(fontsize=6)

    ax = axes[1]
    ax.hist(boot_results["boot_rho"], bins=80, color=COLORS['lignin'], alpha=0.7, edgecolor='black', linewidth=0.3)
    ax.axvline(sc["spearman_rho"], color=COLORS['highlight'], linestyle='--', linewidth=1.5, label=f'\u03c1 = {sc["spearman_rho"]:.3f}')
    ax.axvline(boot_results["rho_ci"][0], color='gray', linestyle=':', linewidth=1)
    ax.axvline(boot_results["rho_ci"][1], color='gray', linestyle=':', linewidth=1)
    ax.set_xlabel('Spearman \u03c1')
    ax.set_title('Spearman \u03c1', fontsize=8, fontweight='bold')
    ax.legend(fontsize=6)

    ax = axes[2]
    ax.hist(boot_results["boot_diff"], bins=80, color=COLORS['pectin'], alpha=0.7, edgecolor='black', linewidth=0.3)
    ax.axvline(gc["mean_diff"], color=COLORS['highlight'], linestyle='--', linewidth=1.5, label=f'\u0394 = {gc["mean_diff"]:.1f}%')
    ax.axvline(0, color='black', linestyle='-', linewidth=1)
    ax.axvline(boot_results["diff_ci"][0], color='gray', linestyle=':', linewidth=1)
    ax.axvline(boot_results["diff_ci"][1], color='gray', linestyle=':', linewidth=1)
    ax.set_xlabel('Mean Difference (%)')
    ax.set_title('Mean Difference', fontsize=8, fontweight='bold')
    ax.legend(fontsize=6)

    fig.suptitle('Figure S8: Bootstrap Distributions (100,000 resamples)', fontsize=9, fontweight='bold')
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS8_bootstrap_distributions.png')
    plt.close(fig)
    print("  Fig S8: Bootstrap distributions saved")


def figS9_loo(loo_results, stats_results, outdir):
    sc = stats_results["spearman"]
    results = loo_results["loo_results"]

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 3))
    y_pos = np.arange(len(results))
    rhos = [r["rho"] for r in results]
    colors_bar = [COLORS['cellulose'] if r >= sc["spearman_rho"] else COLORS['highlight'] for r in rhos]

    ax.barh(y_pos, rhos, color=colors_bar, edgecolor='black', linewidth=0.5, height=0.6)
    for i, r in enumerate(rhos):
        ax.text(r + 0.01, i, f'{r:.3f}', va='center', fontsize=7)

    ax.axvline(sc["spearman_rho"], color='black', linestyle='--', linewidth=1.5,
               label=f'Full \u03c1 = {sc["spearman_rho"]:.3f}')
    labels = [f'Remove {r["removed"]}\n({r["removed_substrate"]})' for r in results]
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=7)
    ax.set_xlabel('Spearman \u03c1')
    ax.set_title('Figure S9: Leave-One-Out Sensitivity Analysis', fontsize=9, fontweight='bold')
    ax.legend(loc='lower right', fontsize=7)
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS9_sensitivity_loo.png')
    plt.close(fig)
    print("  Fig S9: LOO sensitivity saved")


def figS10_dielectric_detailed(dielectric_results, outdir):
    dr = dielectric_results

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 4.5))

    ax.fill_between(dr["x_pred"], dr["y_pred"] - dr["pred_band"], dr["y_pred"] + dr["pred_band"],
                     alpha=0.12, color=COLORS['cellulose'], label='95% prediction interval')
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
    jute_dev = dr["jute_predicted"] - DIELECTRIC_OUTLIER["epsilon_r"]
    ax.annotate(f'Jute (twill weave)\nObserved: {DIELECTRIC_OUTLIER["epsilon_r"]}\n'
                f'Predicted: {dr["jute_predicted"]:.1f}\nDeviation: {jute_dev:.1f}',
                (DIELECTRIC_OUTLIER["lignin_pct"], DIELECTRIC_OUTLIER["epsilon_r"]),
                xytext=(-80, 30), textcoords='offset points', fontsize=7, color=COLORS['highlight'],
                arrowprops=dict(arrowstyle='->', color=COLORS['highlight'], lw=1))

    ax.plot(DIELECTRIC_OUTLIER["lignin_pct"], dr["jute_predicted"], '^',
            color=COLORS['pectin'], markersize=10, markeredgecolor='black', markeredgewidth=0.6, zorder=4)

    eq_str = f'$\\epsilon_r$ = {dr["slope"]:.2f} $\\times$ L% + {dr["intercept"]:.2f}'
    stat_str = f'r = {dr["dielectric_r"]:.3f}, R$^2$ = {dr["dielectric_r2"]:.3f}, p = {dr["dielectric_p"]:.3f}'
    s_res_str = f'$s_{{res}}$ = {dr["s_res"]:.2f}'
    props = dict(boxstyle='round,pad=0.4', facecolor='lightyellow', edgecolor='gray', alpha=0.9)
    ax.text(0.02, 0.95, f'{eq_str}\n{stat_str}\n{s_res_str}', transform=ax.transAxes, fontsize=8,
            va='top', bbox=props)

    ax.set_xlabel('Lignin Content (%)')
    ax.set_ylabel('Dielectric Permittivity $\\epsilon_r$ (50 Hz)')
    ax.set_title('Figure S10: Dielectric Regression (Detailed)\nRobustness check with full interval analysis',
                  fontsize=9, fontweight='bold')
    ax.legend(loc='lower right', fontsize=7)
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS10_dielectric_detailed.png')
    plt.close(fig)
    print("  Fig S10: Dielectric detailed saved")


def figS12_violins(mc_results, outdir):
    fiber_order = ["cotton", "lyocell", "linen", "hemp", "jute"]
    fiber_labels = ["Cotton\n(0.3%)", "Lyocell\n(0%)", "Linen\n(3.5%)", "Hemp\n(6%)", "Jute\n(12%)"]

    data = [mc_results["distributions"][name] for name in fiber_order]
    fiber_colors = [COLORS['cellulose'], COLORS['lyocell'], COLORS['lignin'], COLORS['lignin'], COLORS['lignin']]

    fig, ax = plt.subplots(figsize=(FRONTIERS_WIDTH_IN, 4))
    vp = ax.violinplot(data, positions=range(len(fiber_order)), showmedians=True, showextrema=False)

    for i, body in enumerate(vp['bodies']):
        body.set_facecolor(fiber_colors[i])
        body.set_alpha(0.6)
        body.set_edgecolor('black')
        body.set_linewidth(0.8)
    vp['cmedians'].set_color('black')
    vp['cmedians'].set_linewidth(1.5)

    for i, name in enumerate(fiber_order):
        obs = FIBERS[name]["obs_retention"]
        if obs is not None:
            ax.plot(i, obs, 'D', color=COLORS['highlight'], markersize=9,
                    markeredgecolor='black', markeredgewidth=0.6, zorder=4)

    ax.set_xticks(range(len(fiber_order)))
    ax.set_xticklabels(fiber_labels)
    ax.set_ylabel('Cu Retention after 20 Wash Cycles (%)')
    ax.set_title('Figure S12: Monte Carlo Retention Distributions (Violin Plots)',
                  fontsize=9, fontweight='bold')

    legend_items = [
        plt.Line2D([0], [0], color='black', linewidth=1.5, label='Median'),
        plt.Line2D([0], [0], marker='D', color='w', markerfacecolor=COLORS['highlight'],
                    markersize=7, markeredgecolor='black', label='Observed'),
    ]
    ax.legend(handles=legend_items, loc='lower right', fontsize=7)
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS12_mc_retention_violins.png')
    plt.close(fig)
    print("  Fig S12: MC violin plots saved")


def figS13_ratio(mc_results, outdir):
    ratio = mc_results["ratio_linen_cotton"]
    rs = mc_results["ratio_summary"]

    fig, ax = plt.subplots(figsize=(FRONTIERS_HALF_IN, 3.5))
    ax.hist(ratio, bins=80, color=COLORS['pectin'], alpha=0.7, edgecolor='black', linewidth=0.3)
    ax.axvline(1.0, color='black', linestyle='--', linewidth=1.5, label='Ratio = 1.0')
    ax.axvline(rs["median"], color=COLORS['pectin'], linestyle='-', linewidth=2,
               label=f'Median = {rs["median"]:.3f}')
    ax.axvline(rs["ci_low"], color='gray', linestyle=':', linewidth=1)
    ax.axvline(rs["ci_high"], color='gray', linestyle=':', linewidth=1)

    props = dict(boxstyle='round,pad=0.3', facecolor='lightyellow', edgecolor='gray', alpha=0.9)
    ax.text(0.95, 0.95, f'Median: {rs["median"]:.3f}\nP(ratio > 1): {rs["p_gt1"]:.3f}\n'
            f'95% CI: [{rs["ci_low"]:.3f}, {rs["ci_high"]:.3f}]',
            transform=ax.transAxes, fontsize=7, va='top', ha='right', bbox=props)

    ax.set_xlabel('Linen / Cotton Retention Ratio')
    ax.set_ylabel('Count')
    ax.set_title('Figure S13: Linen/Cotton\nRetention Ratio', fontsize=9, fontweight='bold')
    ax.legend(loc='upper left', fontsize=6)
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS13_mc_ratio_distribution.png')
    plt.close(fig)
    print("  Fig S13: MC ratio distribution saved")


def figS14_charge_transfer(ct_results, outdir):
    from .data import DFT_GAS, CHARGE_TRANSFER

    ligands = ct_results["ligands"]
    ct_vals = ct_results["ct_values"]
    de_vals = ct_results["de_values"]
    bar_colors = [COLORS['cellulose'], COLORS['lignin'], COLORS['lignin'], COLORS['pectin']]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(FRONTIERS_WIDTH_IN, 3.5))

    x = np.arange(len(ligands))
    ax1.bar(x, ct_vals, color=bar_colors, edgecolor='black', linewidth=0.6)
    for i, v in enumerate(ct_vals):
        ax1.text(i, v + 0.005, f'{v:.3f}', ha='center', fontsize=7)
    ax1.set_xticks(x)
    ax1.set_xticklabels([l.capitalize() for l in ligands], fontsize=7)
    ax1.set_ylabel('Charge Transfer (electrons)')
    ax1.set_title('(a) Mulliken Charge Transfer', fontsize=8, fontweight='bold')

    ax2.scatter(ct_vals, de_vals, c=bar_colors, s=80, edgecolors='black', linewidth=0.6, zorder=3)
    ct_fit = np.linspace(min(ct_vals) - 0.02, max(ct_vals) + 0.02, 100)
    de_fit = ct_results["ct_slope"] * ct_fit + ct_results["ct_intercept"]
    ax2.plot(ct_fit, de_fit, '-', color='gray', linewidth=1, zorder=2)

    for i, lig in enumerate(ligands):
        ax2.annotate(lig.capitalize(), (ct_vals[i], de_vals[i]),
                     xytext=(5, 5), textcoords='offset points', fontsize=6.5)

    props = dict(boxstyle='round,pad=0.3', facecolor='lightyellow', edgecolor='gray', alpha=0.9)
    ax2.text(0.05, 0.95, f'r = {ct_results["ct_r"]:.3f}\np = {ct_results["ct_p"]:.3f}',
             transform=ax2.transAxes, fontsize=8, va='top', bbox=props)
    ax2.set_xlabel('Charge Transfer (electrons)')
    ax2.set_ylabel(r'|$\Delta E$| (kcal/mol)')
    ax2.set_title('(b) Charge Transfer vs Binding Energy', fontsize=8, fontweight='bold')

    fig.suptitle('Figure S14: NBO/Mulliken Charge Transfer Analysis', fontsize=9, fontweight='bold')
    plt.tight_layout()
    fig.savefig(f'{outdir}/figS14_charge_transfer_nbo.png')
    plt.close(fig)
    print("  Fig S14: Charge transfer analysis saved")


def generate_supp_figures(stats_results, mc_results, outdir):
    print("\n--- Generating Supplementary Figures ---")
    figS1_geometries(outdir)
    figS2_smd_comparison(outdir)
    figS3_pi_coordination(outdir)
    figS4_mc_predictions(mc_results, outdir)
    figS5_forest_plot(outdir)
    figS7_permutation(stats_results["permutation"], outdir)
    figS8_bootstrap(stats_results["bootstrap"], stats_results, outdir)
    figS9_loo(stats_results["loo"], stats_results, outdir)
    figS10_dielectric_detailed(stats_results["dielectric"], outdir)
    figS12_violins(mc_results, outdir)
    figS13_ratio(mc_results, outdir)
    figS14_charge_transfer(stats_results["charge_transfer"], outdir)
    print("  All 12 supplementary figures generated (PNG)")
