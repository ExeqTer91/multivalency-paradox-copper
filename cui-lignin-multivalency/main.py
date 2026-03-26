import os
import sys
import json
import numpy as np
import pandas as pd

np.random.seed(42)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.style import apply_style
from src.stats import run_all_stats
from src.thermo_model import monte_carlo_model
from src.figures_main import generate_main_figures
from src.figures_supp import generate_supp_figures

OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outputs')
FIG_DIR = os.path.join(OUTDIR, 'figures')
DATA_DIR = os.path.join(OUTDIR, 'data')
DOCS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'docs')


def ensure_dirs():
    for d in [OUTDIR, FIG_DIR, DATA_DIR, DOCS_DIR]:
        os.makedirs(d, exist_ok=True)


def save_statistics(stats_results, mc_results):
    all_stats = stats_results["all_stats"]
    with open(os.path.join(DATA_DIR, 'statistics_summary.json'), 'w') as f:
        json.dump(all_stats, f, indent=2, default=str)

    boot = stats_results["bootstrap"]
    boot_df = pd.DataFrame({
        'boot_d': boot["boot_d"][:1000],
        'boot_rho': boot["boot_rho"][:1000],
        'boot_diff': boot["boot_diff"][:1000],
    })
    boot_df.to_csv(os.path.join(DATA_DIR, 'bootstrap_results.csv'), index=False)

    mc_rows = []
    for name, dist in mc_results["distributions"].items():
        mc_rows.append({
            'fiber': name,
            'median': np.median(dist),
            'mean': np.mean(dist),
            'ci_low': np.percentile(dist, 2.5),
            'ci_high': np.percentile(dist, 97.5),
            'obs_retention': mc_results["summary"][name]["obs_retention"],
        })
    pd.DataFrame(mc_rows).to_csv(os.path.join(DATA_DIR, 'mc_thermo_results.csv'), index=False)

    perm = stats_results["permutation"]
    perm_df = pd.DataFrame({
        'allocation': [str(a) for a in perm["all_allocations"]],
        'mean_diff': perm["all_diffs"],
    })
    perm_df.to_csv(os.path.join(DATA_DIR, 'permutation_results.csv'), index=False)

    loo = stats_results["loo"]
    loo_df = pd.DataFrame(loo["loo_results"])
    loo_df.to_csv(os.path.join(DATA_DIR, 'loo_sensitivity.csv'), index=False)

    print("\n  All data files saved to outputs/data/")


def generate_results_summary(stats_results, mc_results):
    s = stats_results["all_stats"]
    rs = mc_results["ratio_summary"]

    summary = f"""# Results Summary

## Group Comparison
- Cotton: {s['cotton_mean']:.2f} +/- {s['cotton_sd']:.2f}% (n=3)
- High-lignin: {s['highlignin_mean']:.2f} +/- {s['highlignin_sd']:.2f}% (n=2)
- Mean difference: {s['mean_diff']:.2f}%
- Welch's t-test: p = {s['welch_p']:.4f}
- Cohen's d = {s['cohens_d']:.2f}

## Spearman Rank Correlation (n=5 natural fibers)
- rho = {s['spearman_rho']:.3f}, p = {s['spearman_p']:.3f}

## Exact Permutation Test
- p = {s['perm_p']:.2f} ({int(s['perm_p']*10)}/10 permutations >= observed)

## Bootstrap Analysis (100,000 resamples)
- Cohen's d 95% CI: [{s['boot_d_ci'][0]:.2f}, {s['boot_d_ci'][1]:.2f}], P(d>0) = {s['p_d_gt0']:.3f}
- Spearman rho 95% CI: [{s['boot_rho_ci'][0]:.3f}, {s['boot_rho_ci'][1]:.3f}], P(rho>0) = {s['p_rho_gt0']:.3f}
- Mean diff 95% CI: [{s['boot_diff_ci'][0]:.1f}, {s['boot_diff_ci'][1]:.1f}], P(diff>0) = {s['p_diff_gt0']:.3f}

## Leave-One-Out Sensitivity
- Minimum rho = {s['loo_min_rho']:.3f}

## Dielectric Regression (n=4 plain-weave)
- r = {s['dielectric_r']:.3f}, p = {s['dielectric_p']:.3f}
- Jute predicted: {s['jute_predicted']:.1f} vs observed: 4.72

## Charge Transfer Correlation
- r = {s['ct_r']:.3f}, p = {s['ct_p']:.3f}

## Monte Carlo Thermodynamic Model
- Linen/Cotton ratio: median = {rs['median']:.3f}, P(ratio>1) = {rs['p_gt1']:.3f}

## Power Analysis
- 80% power at alpha=0.05: n = {s['n_80_power']:.0f} per group
- 90% power at alpha=0.05: n = {s['n_90_power']:.0f} per group
"""
    with open(os.path.join(DOCS_DIR, 'results_summary.md'), 'w') as f:
        f.write(summary)
    print("  Results summary saved to docs/results_summary.md")


def verify_all(stats_results, mc_results):
    s = stats_results["all_stats"]
    rs = mc_results["ratio_summary"]

    checks = {
        "Cohen's d = 2.02":           abs(s['cohens_d'] - 2.02) < 0.01,
        "Spearman rho = 0.894":       abs(s['spearman_rho'] - 0.894) < 0.001,
        "Spearman p = 0.041":         abs(s['spearman_p'] - 0.041) < 0.005,
        "Cotton mean = 55.5":         abs(s['cotton_mean'] - 55.53) < 0.1,
        "Cotton SD = 14.9":           abs(s['cotton_sd'] - 14.9) < 0.5,
        "High-lignin mean = 80.2":    abs(s['highlignin_mean'] - 80.15) < 0.1,
        "High-lignin SD = 0.5":       abs(s['highlignin_sd'] - 0.495) < 0.1,
        "Welch p ~ 0.10":            0.05 < s['welch_p'] < 0.20,
        "Permutation p = 0.10":       abs(s['perm_p'] - 0.10) < 0.01,
        "LOO min rho ~ 0.775":       abs(s['loo_min_rho'] - 0.775) < 0.15,
        "Dielectric r = 0.995":       abs(s['dielectric_r'] - 0.995) < 0.002,
        "Dielectric p = 0.005":       abs(s['dielectric_p'] - 0.005) < 0.002,
        "Charge transfer r = 0.995":  abs(s['ct_r'] - 0.995) < 0.002,
        "MC ratio median ~ 1.03":    0.98 < rs['median'] < 1.10,
        "MC P(ratio>1) ~ 0.80":      0.65 < rs['p_gt1'] < 0.95,
        "No S6 figure":              not os.path.exists(os.path.join(FIG_DIR, 'figS6_funnel_plot.png')),
        "No S11 figure":             not os.path.exists(os.path.join(FIG_DIR, 'figS11_xi_eff_distribution.png')),
    }

    print("\n" + "=" * 60)
    print("VERIFICATION RESULTS")
    print("=" * 60)
    all_pass = True
    for name, result in checks.items():
        status = "PASS" if result else "FAIL"
        if not result:
            all_pass = False
        print(f"  [{status}]  {name}")

    fig_files = ['fig1_dft_binding_energies.png', 'fig2_thermodynamic_predictions.png',
                 'fig3_meta_analysis_scatter.png', 'fig4_dielectric_regression.png',
                 'fig5_multivalency_schematic.png']
    all_figs = all(os.path.exists(os.path.join(FIG_DIR, f)) for f in fig_files)
    status = "PASS" if all_figs else "FAIL"
    if not all_figs:
        all_pass = False
    print(f"  [{status}]  All 5 main figures exist")

    print("=" * 60)
    result_msg = 'ALL CHECKS PASSED' if all_pass else 'SOME CHECKS FAILED'
    print(f"  {result_msg}")
    print("=" * 60)
    return all_pass


def main():
    print("=" * 60)
    print("Cu-Lignin Multivalency Paper")
    print("Computational Backend & Figure Generation")
    print("=" * 60)

    ensure_dirs()
    apply_style()

    stats_results = run_all_stats()
    mc_results = monte_carlo_model()

    save_statistics(stats_results, mc_results)

    generate_main_figures(stats_results, mc_results, FIG_DIR)
    generate_supp_figures(stats_results, mc_results, FIG_DIR)

    passed = verify_all(stats_results, mc_results)

    generate_results_summary(stats_results, mc_results)

    fig_count = len([f for f in os.listdir(FIG_DIR) if f.endswith(('.png', '.pdf'))])
    print(f"\n{'=' * 60}")
    print(f"COMPLETE: {fig_count} figure files generated")
    print(f"  Figures: {FIG_DIR}/")
    print(f"  Data:    {DATA_DIR}/")
    print(f"  Summary: docs/results_summary.md")
    print(f"{'=' * 60}")


if __name__ == '__main__':
    main()
