import numpy as np
from scipy import stats as sp_stats
from itertools import combinations
from .data import (META_STUDIES, CHARGE_TRANSFER, DFT_GAS,
                   DIELECTRIC_PLAIN_WEAVE, DIELECTRIC_OUTLIER)


def group_comparison():
    cotton = [s["retention"] for s in META_STUDIES if s["substrate"] == "cotton"]
    highlignin = [s["retention"] for s in META_STUDIES if s["substrate"] in ("linen", "jute")]

    cotton_mean = np.mean(cotton)
    cotton_sd = np.std(cotton, ddof=1)
    hl_mean = np.mean(highlignin)
    hl_sd = np.std(highlignin, ddof=1)
    delta = hl_mean - cotton_mean

    t_stat, welch_p = sp_stats.ttest_ind(highlignin, cotton, equal_var=False)

    n1, n2 = len(cotton), len(highlignin)
    pooled_sd = np.sqrt(((n1 - 1) * cotton_sd**2 + (n2 - 1) * hl_sd**2) / (n1 + n2 - 2))
    cohens_d = delta / pooled_sd

    u_stat, mann_p = sp_stats.mannwhitneyu(highlignin, cotton, alternative='greater')

    return {
        "cotton_values": cotton,
        "highlignin_values": highlignin,
        "cotton_mean": cotton_mean,
        "cotton_sd": cotton_sd,
        "highlignin_mean": hl_mean,
        "highlignin_sd": hl_sd,
        "mean_diff": delta,
        "welch_t": t_stat,
        "welch_p": welch_p,
        "cohens_d": cohens_d,
        "pooled_sd": pooled_sd,
        "mann_u": u_stat,
        "mann_p": mann_p,
    }


def spearman_correlation():
    natural = [s for s in META_STUDIES if s["substrate"] != "lyocell"]
    lignin_pcts = [s["lignin_pct"] for s in natural]
    retentions = [s["retention"] for s in natural]
    rho, p = sp_stats.spearmanr(lignin_pcts, retentions)
    return {"spearman_rho": rho, "spearman_p": p,
            "lignin_pcts": lignin_pcts, "retentions": retentions}


def permutation_test():
    natural = [s for s in META_STUDIES if s["substrate"] != "lyocell"]
    retentions = [s["retention"] for s in natural]
    n = len(retentions)

    cotton_idx = [i for i, s in enumerate(natural) if s["substrate"] == "cotton"]
    hl_idx = [i for i, s in enumerate(natural) if s["substrate"] in ("linen", "jute")]

    obs_diff = np.mean([retentions[i] for i in hl_idx]) - np.mean([retentions[i] for i in cotton_idx])

    all_diffs = []
    all_allocations = []
    count_ge = 0
    for combo in combinations(range(n), 2):
        hl_group = [retentions[i] for i in combo]
        cotton_group = [retentions[i] for i in range(n) if i not in combo]
        diff = np.mean(hl_group) - np.mean(cotton_group)
        all_diffs.append(diff)
        all_allocations.append(combo)
        if diff >= obs_diff:
            count_ge += 1

    perm_p = count_ge / len(all_diffs)

    return {
        "obs_diff": obs_diff,
        "all_diffs": all_diffs,
        "all_allocations": all_allocations,
        "perm_p": perm_p,
        "n_permutations": len(all_diffs),
        "count_ge": count_ge,
    }


def bootstrap_analysis(n_boot=100000, seed=42):
    rng = np.random.RandomState(seed)
    natural = [s for s in META_STUDIES if s["substrate"] != "lyocell"]

    cotton = np.array([s["retention"] for s in META_STUDIES if s["substrate"] == "cotton"])
    highlignin = np.array([s["retention"] for s in META_STUDIES if s["substrate"] in ("linen", "jute")])
    lignin_pcts = np.array([s["lignin_pct"] for s in natural])
    retentions = np.array([s["retention"] for s in natural])

    boot_d = np.zeros(n_boot)
    boot_rho = np.zeros(n_boot)
    boot_diff = np.zeros(n_boot)

    n_c, n_h, n_nat = len(cotton), len(highlignin), len(natural)

    for i in range(n_boot):
        c_samp = cotton[rng.randint(0, n_c, n_c)]
        h_samp = highlignin[rng.randint(0, n_h, n_h)]

        c_mean, c_sd = np.mean(c_samp), np.std(c_samp, ddof=1)
        h_mean, h_sd = np.mean(h_samp), np.std(h_samp, ddof=1)
        delta = h_mean - c_mean
        boot_diff[i] = delta

        pooled = np.sqrt(((n_c - 1) * c_sd**2 + (n_h - 1) * h_sd**2) / (n_c + n_h - 2))
        boot_d[i] = delta / pooled if pooled > 1e-10 else np.sign(delta) * 10.0

        idx = rng.randint(0, n_nat, n_nat)
        lp = lignin_pcts[idx]
        rt = retentions[idx]
        if np.std(lp) > 0 and np.std(rt) > 0:
            boot_rho[i], _ = sp_stats.spearmanr(lp, rt)
        else:
            boot_rho[i] = 0.0

    return {
        "boot_d": boot_d,
        "boot_rho": boot_rho,
        "boot_diff": boot_diff,
        "d_ci": (np.percentile(boot_d, 2.5), np.percentile(boot_d, 97.5)),
        "rho_ci": (np.percentile(boot_rho, 2.5), np.percentile(boot_rho, 97.5)),
        "diff_ci": (np.percentile(boot_diff, 2.5), np.percentile(boot_diff, 97.5)),
        "p_d_gt0": np.mean(boot_d > 0),
        "p_rho_gt0": np.mean(boot_rho > 0),
        "p_diff_gt0": np.mean(boot_diff > 0),
    }


def leave_one_out():
    natural = [s for s in META_STUDIES if s["substrate"] != "lyocell"]
    lignin_pcts = [s["lignin_pct"] for s in natural]
    retentions = [s["retention"] for s in natural]
    n = len(natural)

    results = []
    for i in range(n):
        lp = [lignin_pcts[j] for j in range(n) if j != i]
        rt = [retentions[j] for j in range(n) if j != i]
        rho, _ = sp_stats.spearmanr(lp, rt)
        results.append({
            "removed": natural[i]["ref"],
            "removed_substrate": natural[i]["substrate"],
            "rho": rho,
        })

    min_rho = min(r["rho"] for r in results)
    return {"loo_results": results, "loo_min_rho": min_rho}


def dielectric_regression():
    x = np.array([d["lignin_pct"] for d in DIELECTRIC_PLAIN_WEAVE])
    y = np.array([d["epsilon_r"] for d in DIELECTRIC_PLAIN_WEAVE])

    slope, intercept, r, p, se = sp_stats.linregress(x, y)

    n = len(x)
    x_mean = np.mean(x)
    ss_x = np.sum((x - x_mean)**2)
    s_res = np.sqrt(np.sum((y - (slope * x + intercept))**2) / (n - 2))

    x_pred = np.linspace(-0.5, 14, 200)
    y_pred = slope * x_pred + intercept

    t_val = sp_stats.t.ppf(0.975, n - 2)
    conf_band = t_val * s_res * np.sqrt(1.0 / n + (x_pred - x_mean)**2 / ss_x)
    pred_band = t_val * s_res * np.sqrt(1.0 + 1.0 / n + (x_pred - x_mean)**2 / ss_x)

    jute_pred = slope * DIELECTRIC_OUTLIER["lignin_pct"] + intercept

    return {
        "slope": slope,
        "intercept": intercept,
        "dielectric_r": r,
        "dielectric_r2": r**2,
        "dielectric_p": p,
        "se_slope": se,
        "s_res": s_res,
        "x_pred": x_pred,
        "y_pred": y_pred,
        "conf_band": conf_band,
        "pred_band": pred_band,
        "jute_predicted": jute_pred,
        "jute_observed": DIELECTRIC_OUTLIER["epsilon_r"],
    }


def charge_transfer_correlation():
    ligands = ["methanol", "phenol", "guaiacol", "galacturonic"]
    ct = np.array([CHARGE_TRANSFER[l] for l in ligands])
    de = np.array([abs(DFT_GAS[l]["dE"]) for l in ligands])

    r, p = sp_stats.pearsonr(ct, de)
    slope, intercept, _, _, se = sp_stats.linregress(ct, de)

    return {
        "ct_r": r,
        "ct_p": p,
        "ct_slope": slope,
        "ct_intercept": intercept,
        "ct_se": se,
        "ct_values": ct.tolist(),
        "de_values": de.tolist(),
        "ligands": ligands,
    }


def power_analysis():
    from statsmodels.stats.power import TTestIndPower
    power_calc = TTestIndPower()
    d = 2.02
    n_80 = power_calc.solve_power(effect_size=d, alpha=0.05, power=0.80, alternative='two-sided')
    n_90 = power_calc.solve_power(effect_size=d, alpha=0.05, power=0.90, alternative='two-sided')
    return {"n_80_power": np.ceil(n_80), "n_90_power": np.ceil(n_90), "effect_size": d}


def run_all_stats():
    print("=" * 60)
    print("COMPUTING ALL STATISTICS")
    print("=" * 60)

    gc = group_comparison()
    print(f"\n--- Group Comparison ---")
    print(f"Cotton: {gc['cotton_mean']:.2f} +/- {gc['cotton_sd']:.2f} (n={len(gc['cotton_values'])})")
    print(f"High-lignin: {gc['highlignin_mean']:.2f} +/- {gc['highlignin_sd']:.2f} (n={len(gc['highlignin_values'])})")
    print(f"Mean diff: {gc['mean_diff']:.2f}")
    print(f"Welch t={gc['welch_t']:.3f}, p={gc['welch_p']:.4f}")
    print(f"Cohen's d = {gc['cohens_d']:.2f}")
    print(f"Mann-Whitney U={gc['mann_u']:.1f}, p={gc['mann_p']:.4f}")

    sc = spearman_correlation()
    print(f"\n--- Spearman Correlation (n=5 natural fibers) ---")
    print(f"rho = {sc['spearman_rho']:.3f}, p = {sc['spearman_p']:.3f}")

    pt = permutation_test()
    print(f"\n--- Exact Permutation Test ---")
    print(f"Observed diff = {pt['obs_diff']:.2f}")
    print(f"p = {pt['count_ge']}/{pt['n_permutations']} = {pt['perm_p']:.2f}")

    ba = bootstrap_analysis()
    print(f"\n--- Bootstrap (100k resamples) ---")
    print(f"Cohen's d: 95% CI = ({ba['d_ci'][0]:.2f}, {ba['d_ci'][1]:.2f}), P(d>0) = {ba['p_d_gt0']:.3f}")
    print(f"Spearman rho: 95% CI = ({ba['rho_ci'][0]:.3f}, {ba['rho_ci'][1]:.3f}), P(rho>0) = {ba['p_rho_gt0']:.3f}")
    print(f"Mean diff: 95% CI = ({ba['diff_ci'][0]:.1f}, {ba['diff_ci'][1]:.1f}), P(diff>0) = {ba['p_diff_gt0']:.3f}")

    loo = leave_one_out()
    print(f"\n--- Leave-One-Out Sensitivity ---")
    for r in loo["loo_results"]:
        print(f"  Remove {r['removed']} ({r['removed_substrate']}): rho = {r['rho']:.3f}")
    print(f"  Min rho = {loo['loo_min_rho']:.3f}")

    dr = dielectric_regression()
    print(f"\n--- Dielectric Regression (n=4 plain-weave) ---")
    print(f"epsilon_r = {dr['slope']:.2f} * L% + {dr['intercept']:.2f}")
    print(f"r = {dr['dielectric_r']:.3f}, R^2 = {dr['dielectric_r2']:.3f}, p = {dr['dielectric_p']:.3f}")
    print(f"Jute predicted: {dr['jute_predicted']:.1f}, observed: {dr['jute_observed']}")

    ct = charge_transfer_correlation()
    print(f"\n--- Charge Transfer Correlation ---")
    print(f"r = {ct['ct_r']:.3f}, p = {ct['ct_p']:.3f}")

    pa = power_analysis()
    print(f"\n--- Power Analysis (d={pa['effect_size']}) ---")
    print(f"80% power: n = {pa['n_80_power']:.0f} per group")
    print(f"90% power: n = {pa['n_90_power']:.0f} per group")

    all_stats = {
        "cotton_mean": gc["cotton_mean"],
        "cotton_sd": gc["cotton_sd"],
        "highlignin_mean": gc["highlignin_mean"],
        "highlignin_sd": gc["highlignin_sd"],
        "mean_diff": gc["mean_diff"],
        "welch_t": gc["welch_t"],
        "welch_p": gc["welch_p"],
        "cohens_d": gc["cohens_d"],
        "mann_u": gc["mann_u"],
        "mann_p": gc["mann_p"],
        "spearman_rho": sc["spearman_rho"],
        "spearman_p": sc["spearman_p"],
        "perm_p": pt["perm_p"],
        "perm_obs_diff": pt["obs_diff"],
        "boot_d_ci": list(ba["d_ci"]),
        "boot_rho_ci": list(ba["rho_ci"]),
        "boot_diff_ci": list(ba["diff_ci"]),
        "p_d_gt0": ba["p_d_gt0"],
        "p_rho_gt0": ba["p_rho_gt0"],
        "p_diff_gt0": ba["p_diff_gt0"],
        "loo_min_rho": loo["loo_min_rho"],
        "loo_results": loo["loo_results"],
        "dielectric_r": dr["dielectric_r"],
        "dielectric_p": dr["dielectric_p"],
        "dielectric_r2": dr["dielectric_r2"],
        "dielectric_slope": dr["slope"],
        "dielectric_intercept": dr["intercept"],
        "jute_predicted": dr["jute_predicted"],
        "ct_r": ct["ct_r"],
        "ct_p": ct["ct_p"],
        "n_80_power": pa["n_80_power"],
        "n_90_power": pa["n_90_power"],
    }

    return {
        "all_stats": all_stats,
        "group_comparison": gc,
        "spearman": sc,
        "permutation": pt,
        "bootstrap": ba,
        "loo": loo,
        "dielectric": dr,
        "charge_transfer": ct,
        "power": pa,
    }
