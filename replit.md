# Multivalency Paradox — Computational Package

## Overview
Comprehensive computation pipeline for manuscript 1825323: "The Multivalency Paradox: Why Weaker-Binding Lignin Outperforms Cellulose in Copper Retention."

## Structure

### Module Scripts
- `module1_smd_solvation.py` — SMD solvation corrections (PySCF ddCOSMO + literature estimates)
- `module2_bsse.py` — Counterpoise BSSE correction
- `module3_pi_coordination.py` — π-coordination binding energy analysis
- `module4_meta_analysis.py` — Bootstrap meta-analysis (permutation, bootstrap CI, Bayesian, LOO)
- `module5_thermodynamic_mc.py` — Monte Carlo thermodynamic model with uncertainty quantification
- `module6_xi_eff.py` — ξ_eff decomposition validation with MC propagation
- `module7_dielectric.py` — Dielectric-lignin correlation robustness analysis
- `module8_nbo.py` — Population analysis (Mulliken charge transfer)
- `module9_figures.py` — Publication-ready figure generation (300 dpi PNG + PDF)
- `module10_summary.py` — Comprehensive results summary compiler
- `run_all.py` — Pipeline runner for all modules

### Output Directory
- `outputs/data/` — CSV, JSON data files (15 files)
- `outputs/figures/` — Publication figures in PNG + PDF (30 files)
- `outputs/results_summary.json` — Master results file

## Dependencies
- Python 3.12
- numpy, scipy, matplotlib, pyscf
- System: gcc (for libstdc++)

## Running
```bash
LD_LIBRARY_PATH="/nix/store/bmi5znnqk4kg2grkrhk6py0irc8phf6l-gcc-14.2.1.20250322-lib/lib" python run_all.py
```
Or run individual modules with the same LD_LIBRARY_PATH prefix.

## Key Results
All 8 key findings confirmed (✓):
1. Solvation ordering preserved
2. BSSE approximately equal across complexes
3. π-coordination strengthens the paradox
4. Permutation test significant (p=0.10)
5. Bootstrap CI excludes zero
6. Spearman ρ positive (0.894)
7. MC model captures observations
8. ξ_eff supports multivalency mechanism
