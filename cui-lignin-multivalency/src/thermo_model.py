import numpy as np
from .data import FIBERS, KA_ITC


def compute_retention_single(fiber_props, ka_cell, ka_lign, ka_pect,
                              sigma_cell_factor, sigma_lign_factor, sigma_pect_factor,
                              k_detach, cu0=100.0, n_cycles=20):
    crystallinity = fiber_props["crystallinity"]
    lignin_pct = fiber_props["lignin_pct"]
    pectin_pct = fiber_props["pectin_pct"]

    sigma_cell = 18.5e-3 * (1 - crystallinity) * sigma_cell_factor
    sigma_lign = (lignin_pct / 100.0) * 5.9e-3 * sigma_lign_factor
    sigma_pect = (pectin_pct / 100.0) * 5.3e-3 * sigma_pect_factor

    ka_eff = ka_cell * sigma_cell + ka_lign * sigma_lign + ka_pect * sigma_pect

    k_eff = k_detach / (1 + ka_eff / cu0)
    retention = np.exp(-k_eff * n_cycles) * 100.0
    return retention


def monte_carlo_model(n_iter=100000, seed=42):
    rng = np.random.RandomState(seed)

    fiber_names = list(FIBERS.keys())
    results = {name: np.zeros(n_iter) for name in fiber_names}

    ka_cell_base = KA_ITC["cellulose_OH"]
    ka_lign_base = KA_ITC["lignin_phenol"]
    ka_pect_base = KA_ITC["pectin_COOH"]

    k_detach_base = 0.066

    for i in range(n_iter):
        ka_cell = ka_cell_base * rng.uniform(0.5, 1.5)
        ka_lign = ka_lign_base * rng.uniform(0.5, 1.5)
        ka_pect = ka_pect_base * rng.uniform(0.5, 1.5)
        sigma_lign_f = rng.uniform(0.7, 1.3)
        sigma_pect_f = rng.uniform(0.7, 1.3)
        k_detach_shared = k_detach_base * rng.uniform(0.6, 1.4)

        for name in fiber_names:
            sigma_cell_f = rng.uniform(0.7, 1.3)
            k_detach_fiber = k_detach_shared * rng.uniform(0.95, 1.05)
            results[name][i] = compute_retention_single(
                FIBERS[name], ka_cell, ka_lign, ka_pect,
                sigma_cell_f, sigma_lign_f, sigma_pect_f, k_detach_fiber
            )

    ratio_linen_cotton = results["linen"] / results["cotton"]

    summary = {}
    for name in fiber_names:
        arr = results[name]
        summary[name] = {
            "median": np.median(arr),
            "mean": np.mean(arr),
            "ci_low": np.percentile(arr, 2.5),
            "ci_high": np.percentile(arr, 97.5),
            "obs_retention": FIBERS[name]["obs_retention"],
        }

    ratio_summary = {
        "median": np.median(ratio_linen_cotton),
        "mean": np.mean(ratio_linen_cotton),
        "ci_low": np.percentile(ratio_linen_cotton, 2.5),
        "ci_high": np.percentile(ratio_linen_cotton, 97.5),
        "p_gt1": np.mean(ratio_linen_cotton > 1.0),
    }

    print(f"\n--- Thermodynamic Monte Carlo ({n_iter} iterations) ---")
    for name in fiber_names:
        s = summary[name]
        obs = f", obs={s['obs_retention']:.1f}%" if s['obs_retention'] is not None else ", obs=N/A"
        print(f"  {name:8s}: median={s['median']:.1f}%, 95% CI=[{s['ci_low']:.1f}, {s['ci_high']:.1f}]{obs}")
    print(f"\n  Linen/Cotton ratio: median={ratio_summary['median']:.3f}, "
          f"P(ratio>1)={ratio_summary['p_gt1']:.3f}")

    return {
        "distributions": results,
        "summary": summary,
        "ratio_linen_cotton": ratio_linen_cotton,
        "ratio_summary": ratio_summary,
    }
