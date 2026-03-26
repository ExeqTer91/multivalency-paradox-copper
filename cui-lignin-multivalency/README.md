# Computational Data & Figures: The Multivalency Paradox in Cu-Lignin Textile Systems

**Paper:** "The Multivalency Paradox: Why Weaker-Binding Lignin Outperforms Cellulose in Copper Retention"
**Journal:** Frontiers in Materials (Manuscript ID: 1825323)
**Author:** Andrei Ursachi (ORCID: 0009-0002-6114-5011)

## Overview

This repository contains all computational code, input data, statistical analyses, and publication-quality figures for the manuscript. Every number in the paper is reproducible from this code.

## Quick Start

```bash
pip install -r requirements.txt
python main.py
```

This generates all figures in `outputs/figures/` and all statistics in `outputs/data/`.

## What the Paper Shows

Cu+ binds cellulose-type oxygen 2.3x stronger than lignin-type oxygen per site (DFT), yet lignin-rich textiles retain Cu coatings dramatically better (meta-analysis of 6 studies). The resolution is multivalent cooperative binding: lignin's 3D aromatic network provides many weak sites whose collective avidity overwhelms cellulose's per-site advantage.

## Contents

- `src/data.py` -- All input data (DFT results, meta-analysis data, fiber compositions, dielectric data)
- `src/stats.py` -- Statistical analyses (group comparisons, correlations, bootstrap, permutation test)
- `src/thermo_model.py` -- Thermodynamic retention model with Monte Carlo uncertainty
- `src/figures_main.py` -- Main manuscript figures (1-5)
- `src/figures_supp.py` -- Supplementary figures (S1-S14, excluding S6 and S11)
- `src/style.py` -- Matplotlib style configuration for Frontiers journal format

## Outputs

### Main Figures (PNG + PDF)
1. DFT Cu+ binding energies -- gas phase vs SMD solvation
2. Thermodynamic model predictions vs observed retention
3. Meta-analysis scatter -- lignin content vs Cu retention
4. Dielectric permittivity vs lignin content
5. Multivalency paradox conceptual schematic

### Supplementary Figures (PNG)
- S1: Optimized molecular geometries (schematic)
- S2: Gas phase vs SMD solvation comparison
- S3: O-coordination vs pi-coordination
- S4: Monte Carlo thermodynamic predictions with 95% CI
- S5: Forest plot -- wash durability by study
- S7: Exact permutation test (all 10 allocations)
- S8: Bootstrap distributions (3-panel)
- S9: Leave-one-out sensitivity analysis
- S10: Dielectric regression (detailed)
- S12: Monte Carlo retention violin plots
- S13: Linen/cotton retention ratio distribution
- S14: NBO/Mulliken charge transfer analysis

### Data Files
- `statistics_summary.json` -- All computed statistics
- `bootstrap_results.csv` -- Bootstrap resampling results
- `mc_thermo_results.csv` -- Monte Carlo thermodynamic model results
- `permutation_results.csv` -- Exact permutation test results
- `loo_sensitivity.csv` -- Leave-one-out sensitivity results

## Reproducibility

All random operations use seed=42. Running `main.py` should produce identical outputs on any system with the same package versions.

## License

MIT
