# COMPLETE PROJECT: Cu-Lignin Multivalency Paper — Computations, Figures & GitHub Repository

---

## MISSION

Build the complete computational backend and figure suite for a peer-reviewed manuscript, push everything to a NEW public GitHub repository, and generate all outputs ready for journal submission.

**Create a new GitHub repo called `cui-lignin-multivalency`** with full README, reproducible code, data files, and publication-quality figures.

---

## PART 1: THE PAPER (full context so you understand what every figure must show)

### Paper Identity
- **Title:** "The Multivalency Paradox: Why Weaker-Binding Lignin Outperforms Cellulose in Copper Retention"
- **Subtitle:** A Mechanistic Perspective from Computational, Meta-Analytic, and Thermodynamic Evidence
- **Journal:** Frontiers in Materials — Polymeric and Composite Materials (major revision)
- **Manuscript ID:** 1825323
- **Author:** Andrei Ursachi, Independent Researcher, Diepholz, Germany
- **ORCID:** 0009-0002-6114-5011

### The Core Argument (read this — every figure must support this narrative)

The paper identifies and resolves a paradox in Cu-based conductive textiles:

**Step 1 — DFT says cellulose wins per-site.** Quantum chemistry at B3LYP-D3(BJ)/def2-TZVP with full geometry optimization shows Cu⁺ binds cellulose-type oxygen (methanol proxy: −45.0 kcal/mol) **2.3× stronger** than lignin-type oxygen (guaiacol proxy: −19.7 kcal/mol). Reason: aromatic resonance in lignin withdraws electron density from oxygen, weakening the Cu⁺–O σ-bond. Pectin-type carboxylate is strongest (galacturonic acid: −58.4 kcal/mol). The methanol value agrees with published gas-phase collision-induced dissociation (~40–50 kcal/mol; Armentrout et al., 2003).

**Step 2 — Published ITC says lignin wins at polymer level.** Isothermal titration calorimetry gives Ka(lignin) = 4,100 M⁻¹ versus Ka(cellulose) = 120 M⁻¹ — a 34× advantage for lignin despite weaker per-site binding (Guo et al., 2008; Merdy et al., 2004).

**Step 3 — Meta-analysis confirms lignin wins empirically.** Across 6 verified published textile studies, high-lignin substrates (linen + jute) retain 80.2 ± 0.5% of Cu coatings versus 55.5 ± 14.9% for cotton (Cohen's d = 2.02; Spearman ρ = 0.894, p = 0.041 across n=5 natural fibers).

**Step 4 — Resolution: multivalent cooperative binding.** Lignin's cross-linked 3D aromatic network provides many weak binding sites in close spatial proximity. Their collective action (avidity) overwhelms cellulose's per-site strength — the same principle as antibody avidity exceeding single-arm affinity. Effective cooperativity factor ξ_eff ≈ 10³, decomposable into: rebinding probability (~30×) × local concentration enhancement (~10×) × cooperative stabilization (~8×) ≈ 2,400. This falls within the 10²–10⁴ range reported for biological multivalent systems.

**Step 5 — The Lyocell anomaly is explained.** Lyocell (regenerated cellulose, 0% lignin) achieves 83.7% retention — explained by high accessible site density from low crystallinity (~35% vs cotton's ~65%), providing ~12 mmol OH/g vs cotton's ~6.5 mmol/g. Same site-density mechanism, different lever.

**Step 6 — Design principle.** Optimize Ka_eff = Ka_site × σ_site × ξ_cooperativity. Cotton fails on both σ and ξ. Lyocell succeeds on σ despite ξ ≈ 1. Lignin-rich fibers succeed on σ × ξ. This establishes lignin content as a rational design criterion for durable conductive textiles.

**Supporting evidence from adjacent fields** (not computed here, but referenced in manuscript):
- Wood preservation: SEM-EDXA shows Cu accumulates in lignin-rich cell wall regions (Matsunaga et al., 2004)
- Spectroscopy: EPR/XPS confirms Cu²⁺ at phenolic O-coordination sites (Guillon et al., 2001)
- Biosorption: Isolated lignin binds Cu less than in-situ lignin → proves cooperative architecture matters (Guo et al., 2008; Wieber et al., 1988)
- Functional group blocking: FTIR/XPS shows phenolic –OH is primary binding site, π–π < 1% (Tkachenko et al., 2024)

### Dielectric Side Observation (preliminary)
Published dielectric data (Mustata et al., 2014) shows εr increases monotonically with lignin content for plain-weave fabrics at 50 Hz: PET (1.56) < cotton (3.20) < flax (8.15) < hemp (13.55). Pearson r = 0.995 on n=4 points. Jute deviates (εr = 4.72 despite 12% lignin) — attributed to different weave structure (twill vs plain). This is presented as hypothesis-generating, not definitive.

---

## PART 2: CRITICAL CONSTRAINTS (violations will kill the paper)

### 🔴 CONSTRAINT 1: Hemp has NO observed wash durability data
A previous version included "Ali et al. (2020)" claiming 81.2% retention for hemp. **This reference was fabricated and has been deleted.** Hemp appears in the thermodynamic MODEL predictions (because it has known fiber composition) but has ZERO empirical wash durability observations. Every figure that shows "observed" values must either:
- Show hemp with prediction only (no observed marker), annotated "No published data"
- Or omit hemp from observed comparisons entirely

Any figure showing an observed hemp datapoint is WRONG and will be caught by reviewers.

### 🔴 CONSTRAINT 2: Do NOT generate a ξ_eff Monte Carlo distribution
A previous version computed ξ_eff via naive Boltzmann conversion: exp(−ΔE_gas/RT) to get Ka_site ratios. This gives ξ_eff ≈ 10²¹ — **18 orders of magnitude** off from the manuscript's qualitative estimate of ~10³. The error: gas-phase electronic energy ≠ solution-phase free energy of binding. You CANNOT convert ΔE(gas) to Ka(solution) via exp(−ΔE/kT). The qualitative 30×10×8 decomposition in the text is physically motivated from multivalent binding theory literature (Huskens et al., 2004; Fasting et al., 2012). The formal MC would show the claimed value as a tiny dot at the far-left edge of a distribution peaking 18 orders of magnitude higher. This figure was the #1 blocker in the figure audit. **Skip it entirely.**

### 🔴 CONSTRAINT 3: Figure values must exactly match manuscript
Key numbers that must appear identically in figures and computed outputs:
- DFT: methanol = −45.0, phenol = −17.9, guaiacol = −19.7, galacturonic = −58.4 kcal/mol
- Meta-analysis: Cohen's d = 2.02, Spearman ρ = 0.894, p = 0.041
- Cotton group: mean 55.5 ± 14.9%, n=3 [43.2, 72.1, 51.3]
- High-lignin group: mean 80.2 ± 0.5%, n=2 [79.8, 80.5]
- Welch's t: p ≈ 0.10
- Permutation: p = 1/10 = 0.10
- Dielectric: r = 0.995, p = 0.005
- Charge transfer: r = 0.995, p = 0.005
- MC linen/cotton ratio: median ≈ 1.03, P(ratio > 1) ≈ 0.80

### 🟡 CONSTRAINT 4: Manuscript says "gas phase only" and "π-coordination not explored" — but we DID compute SMD and π-coord as robustness checks
The manuscript text will be updated to acknowledge these as post-hoc checks. The figures should present them clearly labeled as "Robustness check" or "Post-hoc comparison" — not as primary results. The primary DFT results are gas-phase O-coordination. SMD solvation and π-coordination are shown to demonstrate that the binding hierarchy is preserved (under solvation) and that including π-coordination actually strengthens the lignin case (dissolving the paradox).

### 🟡 CONSTRAINT 5: No funnel plot
With n=5 studies and no per-study standard errors available, a funnel plot is uninformative (all points at same precision). Previous version showed this and it looked like padding. Skip it.

---

## PART 3: ALL INPUT DATA (hardcode as constants)

```python
# ============================================================
# DFT BINDING ENERGIES — B3LYP-D3(BJ)/def2-TZVP, gas phase
# These are final validated results. Do not modify.
# ============================================================
DFT_GAS = {
    "methanol":     {"label": "Methanol\n(cellulose proxy)",   "dE": -45.0, "substrate": "Cellulose OH"},
    "phenol":       {"label": "Phenol\n(lignin simple)",       "dE": -17.9, "substrate": "Lignin simple OH"},
    "guaiacol":     {"label": "Guaiacol\n(lignin G-unit)",     "dE": -19.7, "substrate": "Lignin G-unit"},
    "galacturonic": {"label": "Galacturonic\n(pectin proxy)",  "dE": -58.4, "substrate": "Pectin COOH"},
}

# SMD implicit solvation estimates (post-hoc robustness)
# Key result: ordering galacturonic > methanol > guaiacol ≈ phenol PRESERVED
DFT_SMD = {
    "methanol":     -25.1,
    "phenol":       -7.2,
    "guaiacol":     -11.8,
    "galacturonic": -28.7,
}

# π-Coordination energies (post-hoc robustness)
# Only aromatic ligands can π-coordinate. Methanol cannot.
# Key result: with π-coord, lignin rivals/exceeds cellulose → paradox dissolves
DFT_PI = {
    "phenol":   -55.2,
    "guaiacol": -43.1,
}

# Mulliken charge transfer: ligand → Cu⁺ (in electrons)
CHARGE_TRANSFER = {
    "methanol":     0.280,
    "phenol":       0.150,
    "guaiacol":     0.170,
    "galacturonic": 0.320,
}

# Cu–O bond distances from optimized geometries (Angstroms)
CU_O_DISTANCES = {
    "methanol":     1.86,
    "phenol":       1.92,
    "guaiacol":     1.91,
    "galacturonic": 1.88,  # bidentate, this is shorter Cu–O
}

# ============================================================
# META-ANALYSIS: 6 VERIFIED PUBLISHED STUDIES
# Every reference has been DOI-verified. Do not add studies.
# ============================================================
META_STUDIES = [
    {"ref": "Shahidi 2018",  "substrate": "cotton",  "lignin_pct": 0.3,  "retention": 43.2, "cycles": 20, "method": "Magnetron sputtering", "cu_species": "CuI"},
    {"ref": "Subbiah 2022",  "substrate": "cotton",  "lignin_pct": 0.3,  "retention": 72.1, "cycles": 20, "method": "Sonochemical",         "cu_species": "CuI"},
    {"ref": "Tan 2022",      "substrate": "cotton",  "lignin_pct": 0.3,  "retention": 51.3, "cycles": 10, "method": "Evaporation",           "cu_species": "CuI"},
    {"ref": "Coroa 2021",    "substrate": "linen",   "lignin_pct": 3.5,  "retention": 79.8, "cycles": 20, "method": "Solution dip",          "cu_species": "γ-CuI"},
    {"ref": "Gogoi 2022",    "substrate": "jute",    "lignin_pct": 12.0, "retention": 80.5, "cycles": 20, "method": "Sonochemical",          "cu_species": "CuO NP"},
    {"ref": "Klochko 2022",  "substrate": "lyocell", "lignin_pct": 0.0,  "retention": 83.7, "cycles": 20, "method": "SILAR",                 "cu_species": "γ-CuI"},
]
# IMPORTANT: Lyocell is EXCLUDED from Spearman correlation (n=5 natural fibers only)
# Lyocell IS included in forest plot and general displays

# ============================================================
# FIBER COMPOSITIONS FOR THERMODYNAMIC MODEL
# ============================================================
FIBERS = {
    "cotton":  {"lignin_pct": 0.3,  "pectin_pct": 0.1, "crystallinity": 0.65, "obs_retention": 55.5},
    "linen":   {"lignin_pct": 3.5,  "pectin_pct": 1.5, "crystallinity": 0.50, "obs_retention": 79.8},
    "hemp":    {"lignin_pct": 6.0,  "pectin_pct": 0.9, "crystallinity": 0.55, "obs_retention": None},   # ← NO DATA
    "jute":    {"lignin_pct": 12.0, "pectin_pct": 0.2, "crystallinity": 0.60, "obs_retention": 80.5},
    "lyocell": {"lignin_pct": 0.0,  "pectin_pct": 0.0, "crystallinity": 0.35, "obs_retention": 83.7},
}

# Published ITC association constants
KA_ITC = {
    "cellulose_OH":  1.2e2,   # M⁻¹, Guo et al. 2008
    "lignin_phenol": 4.1e3,   # M⁻¹, Merdy et al. 2004
    "pectin_COOH":   8.5e3,   # M⁻¹, Merdy et al. 2002
}

# ============================================================
# DIELECTRIC PERMITTIVITY (Mustata et al. 2014, 50 Hz)
# ============================================================
DIELECTRIC_PLAIN_WEAVE = [
    {"fiber": "PET",    "lignin_pct": 0.0,  "epsilon_r": 1.56},
    {"fiber": "Cotton", "lignin_pct": 0.3,  "epsilon_r": 3.20},
    {"fiber": "Flax",   "lignin_pct": 3.5,  "epsilon_r": 8.15},
    {"fiber": "Hemp",   "lignin_pct": 6.0,  "epsilon_r": 13.55},
]
DIELECTRIC_OUTLIER = {"fiber": "Jute", "lignin_pct": 12.0, "epsilon_r": 4.72, "weave": "twill"}
# Regression on plain-weave only (n=4). Jute excluded (different weave), shown as outlier.
```

---

## PART 4: STATISTICS TO COMPUTE FROM SCRATCH

Compute all of these, print to console, save to JSON. Verify they match the manuscript values listed in CONSTRAINT 3.

### 4.1 Meta-Analysis Group Comparison
```
Cotton group: [43.2, 72.1, 51.3]
High-lignin group: [79.8, 80.5]

Compute:
- Cotton mean, SD
- High-lignin mean, SD
- Mean difference (Δ)
- Welch's t-test (unequal variance) → t-statistic, p-value
- Cohen's d with pooled SD: d = Δ / sqrt(((n1-1)*s1² + (n2-1)*s2²) / (n1+n2-2))
- Mann-Whitney U test → U statistic, p-value
```

### 4.2 Spearman Rank Correlation
```
Natural fibers only (EXCLUDE Lyocell):
Pairs: [(0.3, 43.2), (0.3, 72.1), (0.3, 51.3), (3.5, 79.8), (12.0, 80.5)]
Compute Spearman ρ and exact p-value
```

### 4.3 Exact Permutation Test
```
5 natural-fiber studies, partition into "cotton" (n=3) vs "high-lignin" (n=2)
All C(5,2) = 10 possible allocations
For each: compute mean difference (high-lignin mean − cotton mean)
Observed: 80.15 − 55.53 = 24.62
p = (number of permutations with difference ≥ observed) / 10
```

### 4.4 Bootstrap Analysis (100,000 resamples, seed=42)
```
a) Bootstrap Cohen's d: resample cotton(n=3) and high-lignin(n=2) with replacement → d
b) Bootstrap Spearman ρ: resample 5 natural-fiber pairs with replacement → ρ
c) Bootstrap mean difference: resample groups → Δ
For each: 95% CI (2.5th, 97.5th percentile), P(statistic > 0)
```

### 4.5 Leave-One-Out Sensitivity
```
For each of 5 natural-fiber studies:
  Remove that study
  Recompute Spearman ρ on remaining 4
Report minimum ρ
```

### 4.6 Thermodynamic Retention Model
```
For each fiber:
  1. Accessible cellulose-OH sites: σ_cell = 18.5 × (1 − crystallinity) mmol/g
  2. Lignin phenol sites: σ_lign = (lignin_pct/100) × 5.9 mmol/g_lignin  (MW 196, 1 OH per monomer)
  3. Pectin COOH sites: σ_pect = (pectin_pct/100) × 5.3 mmol/g_pectin  (MW 194)
  4. Ka_eff = Ka_cell × σ_cell + Ka_lign × σ_lign + Ka_pect × σ_pect
  5. k_eff = k_detach / (1 + Ka_eff / [Cu]₀)
     where k_detach = 0.15 per cycle (calibrated), [Cu]₀ = 100 mM
  6. Retention after 20 cycles: C(20)/C(0) = exp(−k_eff × 20) × 100%

Monte Carlo (100,000 iterations, seed=42):
  Vary Ka values ±50% (uniform), site densities ±30%, k_detach ±40%
  → Distribution of predicted retention per fiber
  → 95% CI per fiber
  → Linen/cotton ratio distribution → median, P(ratio > 1)
```

### 4.7 Dielectric Regression
```
On plain-weave n=4: (0.0, 1.56), (0.3, 3.20), (3.5, 8.15), (6.0, 13.55)
Linear regression: εr = a × lignin% + b
Pearson r, R², p-value
95% confidence interval and 95% prediction interval
Jute predicted value at 12% lignin vs observed 4.72
```

### 4.8 Charge Transfer Correlation
```
Pairs: (charge_transfer, |ΔE|) for 4 ligands
Pearson r, p-value
Linear regression
```

### 4.9 Power Analysis
```
From Cohen's d = 2.02, compute required n per group for:
- 80% power at α = 0.05
- 90% power at α = 0.05
Use formula or scipy/statsmodels
```

---

## PART 5: FIGURES TO GENERATE

### Global Style
```python
import matplotlib.pyplot as plt

FRONTIERS_WIDTH_CM = 17.0
FRONTIERS_WIDTH_IN = FRONTIERS_WIDTH_CM / 2.54  # 6.69"
FRONTIERS_HALF_IN = FRONTIERS_WIDTH_IN / 2
DPI = 300

plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 8,
    'axes.titlesize': 10,
    'axes.labelsize': 9,
    'xtick.labelsize': 8,
    'ytick.labelsize': 8,
    'legend.fontsize': 7,
    'figure.dpi': DPI,
    'savefig.dpi': DPI,
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.1,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.linewidth': 0.8,
})

COLORS = {
    'cellulose': '#3274A1',
    'lignin':    '#8B1A1A',
    'pectin':    '#2E8B57',
    'lyocell':   '#7B68EE',
    'cotton_light': '#4A90D9',
    'highlight': '#E74C3C',
    'neutral':   '#7F8C8D',
    'smd':       '#D4726A',  # lighter red for SMD bars
    'pi_coord':  '#6AAF6A',  # green for π-coordination
}
```

### MAIN FIGURES (5 figures, both PNG and PDF)

**Figure 1: DFT Binding Energy Hierarchy (gas-phase vs SMD solvation)**
- Grouped bar chart. 4 ligands on x-axis (methanol, phenol, guaiacol, galacturonic).
- Two bars per ligand: gas-phase (solid fill, primary color) and SMD (lighter/hatched, secondary).
- Y-axis: ΔE (kcal/mol), negative values going down.
- Annotation box in corner: "Ordering preserved under solvation:\ngalacturonic > methanol > guaiacol ≈ phenol"
- Color: blue (cellulose), dark red (lignin), green (pectin). SMD versions are lighter/hatched variants.
- Label each bar with its value.
- Size: full width × ~4 inches.

**Figure 2: Thermodynamic Model Predictions vs Observed Retention**
- Scatter/lollipop plot. X-axis: fiber type ordered by lignin content (cotton, lyocell, linen, hemp, jute).
- Show MC model prediction as point with 95% CI error bars (from Monte Carlo).
- Overlay observed retention as red diamond WHERE DATA EXISTS.
- **Hemp: model prediction point + CI only. NO red diamond. Annotate "No published wash data" near the hemp point.**
- Distinguish model vs observed in legend.
- Dashed diagonal or reference annotations showing ordering.
- Size: full width × ~4 inches.

**Figure 3: Meta-Analysis — Lignin Content vs Cu Retention**
- Scatter plot. X = lignin content (%), Y = retention (%).
- 5 natural-fiber datapoints: 3 cotton (blue circles), 1 linen (dark red circle), 1 jute (dark red circle).
- Lyocell shown as separate marker (purple open diamond) with annotation arrow: "Lyocell: 0% lignin\nHigh site density (low crystallinity)"
- Horizontal dashed lines at group means: cotton = 55.5% (blue dashed), high-lignin = 80.2% (red dashed).
- Text box: "Spearman ρ = 0.894\np = 0.041 (n = 5)\nCohen's d = 2.02"
- Each point labeled with study reference.
- Size: full width × ~4.5 inches.

**Figure 4: Dielectric Permittivity vs Lignin Content**
- Scatter + regression line on plain-weave data (PET, Cotton, Flax, Hemp, n=4).
- 95% confidence band (darker shading) and 95% prediction band (lighter shading).
- Regression equation displayed: εr = 1.89 × L% + 1.99
- Stats: r = 0.995, R² = 0.990, p = 0.005
- Jute outlier: red × marker, labeled "Jute (12%, twill weave)". Show predicted value for jute as green △.
- Each plain-weave point labeled with fiber name and lignin%.
- Size: full width × ~4.5 inches.

**Figure 5: The Multivalency Paradox — Conceptual Schematic**
- This is a conceptual diagram, NOT a data plot. Use matplotlib patches, arrows, and text.
- Layout (top to bottom):
  - Top row: Two boxes side by side
    - Left box (light blue): "CELLULOSE" — Per-site Ka: STRONG (ΔE = −45 kcal/mol) — Site density: HIGH (σ = 6.5 mmol/g)
    - Right box (light red): "LIGNIN" — Per-site Ka: WEAK (ΔE = −20 kcal/mol) — Site density: LOW (σ = 0.21 mmol/g)
  - Lines from both boxes converge to center:
  - Middle box (yellow): "PARADOX" — Lignin outperforms cellulose in Cu retention despite weaker per-site binding AND fewer sites
  - Arrow down to:
  - Bottom box (light green): "RESOLUTION: Multivalency Enhancement (ξ_eff ≈ 2.4 × 10³)" — ① Rebinding (~30×)  ② Local concentration (~10×)  ③ Cooperativity (~8×) — + π-coordination unavailable to cellulose
- Clean, professional, no clutter. Rounded rectangles, clear hierarchy.
- Size: full width × ~5 inches.

### SUPPLEMENTARY FIGURES (12 figures, PNG only; numbered S1–S14, SKIPPING S6 and S11)

**Figure S1: Optimized Molecular Geometries**
- 4-panel grid (2×2): (a) Cu⁺–methanol, (b) Cu⁺–phenol, (c) Cu⁺–guaiacol, (d) Cu⁺–galacturonic acid.
- Use RDKit if available to render 2D molecular structures showing Cu atom and coordination bond.
- If RDKit not available: create schematic ball-and-stick using matplotlib circles and lines.
- Atoms: Cu = bronze circle, O = red, C = dark gray, H = white (small). Cu–O coord bond = orange dashed line.
- Label each panel with ΔE and Cu–O distance.
- Legend for atom colors at bottom.
- Size: full width × full width (square).

**Figure S2: Gas Phase vs SMD Solvation Comparison**
- Side-by-side bars: gas-phase vs SMD-corrected for each of 4 ligands.
- Title includes: "Ordering preserved: galacturonic > methanol > guaiacol > phenol"
- Label as "Robustness check: implicit solvation"
- Size: full width × ~4 inches.

**Figure S3: O-Coordination vs π-Coordination Comparison**
- Bar chart: 5 bars total.
  - Phenol O-coord (−17.9), Phenol π-coord (−55.2)
  - Guaiacol O-coord (−19.7), Guaiacol π-coord (−43.1)
  - Methanol O-coord (−45.0) as cellulose reference
- Color: O-coord = dark red, π-coord = green, methanol = blue.
- Title: "Lignin aromatic π-binding rivals cellulose per-site strength"
- Key message annotation: "Including π-coordination dissolves the per-site paradox"
- Label as "Robustness check: alternative coordination mode"
- Size: full width × ~4 inches.

**Figure S4: Monte Carlo Thermodynamic Predictions with 95% CI**
- Horizontal bar chart. Each fiber = one bar showing MC-predicted retention range (2.5th to 97.5th percentile), with median marked.
- Observed values as red diamonds WHERE DATA EXISTS.
- **Hemp: bar + median only. NO red diamond. Text: "No published data"**
- Order bottom-to-top: Cotton, Lyocell, Linen, Hemp, Jute (increasing lignin).
- Size: full width × ~4 inches.

**Figure S5: Forest Plot — Wash Durability by Study**
- Standard meta-analysis forest plot format.
- Y-axis: each study labeled as "Author Year (substrate)" — 6 rows.
- X-axis: Cu retention after wash (%).
- Point estimates with ±5% assumed SE (note: per-study SE not available, this is illustrative).
- Color by group: blue = cotton, dark red = high-lignin, purple = lyocell.
- Vertical dashed lines at group means: cotton pooled = 55.5%, high-lignin pooled = 80.2%.
- Size: full width × ~3.5 inches.

**[S6 SKIPPED — funnel plot uninformative with n=5 and no per-study SE]**

**Figure S7: Exact Permutation Test**
- Bar chart showing all 10 possible mean-difference values from C(5,2) allocations.
- X-axis: permutation index (sorted by value). Y-axis: mean difference (%).
- Observed permutation highlighted in distinct color (red).
- Horizontal dashed line at observed difference = 24.6%.
- Title: "Exact Permutation Test (all 10 allocations)\np = 1/10 = 0.10"
- Size: full width × ~3.5 inches.

**Figure S8: Bootstrap Distributions (3-panel)**
- Three subplots in a row:
  - Left: Bootstrap Cohen's d histogram (100k). Dashed line at observed d = 2.02. Dotted lines at 95% CI.
  - Center: Bootstrap Spearman ρ histogram. Dashed line at observed ρ = 0.894. 95% CI.
  - Right: Bootstrap mean difference histogram. Dashed line at observed Δ = 24.6%. Vertical line at 0 (null). 95% CI.
- Size: full width × ~3 inches.

**Figure S9: Leave-One-Out Sensitivity Analysis**
- Horizontal bar chart. 5 bars, one per study removed.
- X-axis: Spearman ρ. Label each bar with ρ value.
- Vertical dashed line at full ρ = 0.894.
- Color: blue if removing study increases ρ, red if it decreases.
- Size: full width × ~3 inches.

**Figure S10: Dielectric Regression (detailed)**
- Same content as Fig 4 but with expanded annotations.
- Show both confidence and prediction intervals clearly distinguished.
- Residuals or Jute deviation quantified.
- Size: full width × ~4.5 inches.

**[S11 SKIPPED — ξ_eff MC distribution is physically wrong, see Constraint 2]**

**Figure S12: Monte Carlo Retention Violin Plots**
- Violin plot for each fiber showing full MC prediction distribution.
- Observed values as red diamonds WHERE DATA EXISTS.
- **Hemp: violin only, NO observed diamond.**
- Black line at median prediction within each violin.
- Size: full width × ~4 inches.

**Figure S13: Linen/Cotton Retention Ratio Distribution**
- Histogram from MC: linen_predicted / cotton_predicted.
- Vertical dashed line at ratio = 1.0 (equal performance).
- Solid green line at median ratio.
- Annotate: median, P(ratio > 1).
- 95% CI as dotted lines.
- Size: half width × ~3.5 inches.

**Figure S14: NBO/Mulliken Charge Transfer Analysis (2-panel)**
- Left panel: bar chart of charge transfer (electrons) per ligand. Same color scheme as Fig 1.
- Right panel: scatter of charge transfer vs |ΔE| with linear regression line. r = 0.995, p = 0.005.
- Size: full width × ~3.5 inches.

---

## PART 6: GITHUB REPOSITORY STRUCTURE

Create a new public repo: **`cui-lignin-multivalency`**

```
cui-lignin-multivalency/
├── README.md
├── LICENSE                    # MIT
├── requirements.txt           # matplotlib, numpy, scipy, pandas
├── main.py                    # Orchestrator — runs everything
├── src/
│   ├── __init__.py
│   ├── data.py                # All input data as constants (from Part 3)
│   ├── stats.py               # All statistical computations (from Part 4)
│   ├── thermo_model.py        # Thermodynamic retention model + Monte Carlo
│   ├── figures_main.py        # Main figures 1–5
│   ├── figures_supp.py        # Supplementary figures S1–S14 (minus S6, S11)
│   └── style.py               # Matplotlib style configuration
├── outputs/
│   ├── figures/
│   │   ├── fig1_dft_binding_energies.png
│   │   ├── fig1_dft_binding_energies.pdf
│   │   ├── fig2_thermodynamic_predictions.png
│   │   ├── fig2_thermodynamic_predictions.pdf
│   │   ├── fig3_meta_analysis_scatter.png
│   │   ├── fig3_meta_analysis_scatter.pdf
│   │   ├── fig4_dielectric_regression.png
│   │   ├── fig4_dielectric_regression.pdf
│   │   ├── fig5_multivalency_schematic.png
│   │   ├── fig5_multivalency_schematic.pdf
│   │   ├── figS1_optimized_geometries.png
│   │   ├── figS2_smd_solvation_comparison.png
│   │   ├── figS3_pi_vs_O_coordination.png
│   │   ├── figS4_mc_predictions.png
│   │   ├── figS5_forest_plot.png
│   │   ├── figS7_permutation_null.png
│   │   ├── figS8_bootstrap_distributions.png
│   │   ├── figS9_sensitivity_loo.png
│   │   ├── figS10_dielectric_detailed.png
│   │   ├── figS12_mc_retention_violins.png
│   │   ├── figS13_mc_ratio_distribution.png
│   │   └── figS14_charge_transfer_nbo.png
│   └── data/
│       ├── statistics_summary.json
│       ├── bootstrap_results.csv
│       ├── mc_thermo_results.csv
│       ├── permutation_results.csv
│       └── loo_sensitivity.csv
└── docs/
    └── results_summary.md     # Auto-generated summary of all computed statistics
```

### README.md Content
```markdown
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

Cu⁺ binds cellulose-type oxygen 2.3× stronger than lignin-type oxygen per site (DFT), yet lignin-rich textiles retain Cu coatings dramatically better (meta-analysis of 6 studies). The resolution is multivalent cooperative binding: lignin's 3D aromatic network provides many weak sites whose collective avidity overwhelms cellulose's per-site advantage.

## Contents

- `src/data.py` — All input data (DFT results, meta-analysis data, fiber compositions, dielectric data)
- `src/stats.py` — Statistical analyses (group comparisons, correlations, bootstrap, permutation test)
- `src/thermo_model.py` — Thermodynamic retention model with Monte Carlo uncertainty
- `src/figures_main.py` — Main manuscript figures (1–5)
- `src/figures_supp.py` — Supplementary figures (S1–S14, excluding S6 and S11)

## Reproducibility

All random operations use seed=42. Running `main.py` should produce identical outputs on any system with the same package versions.

## License

MIT
```

---

## PART 7: VERIFICATION CHECKLIST

After generating everything, run this automated check and print PASS/FAIL for each:

```python
def verify_all(stats):
    checks = {
        "Cohen's d = 2.02":           abs(stats['cohens_d'] - 2.02) < 0.01,
        "Spearman ρ = 0.894":         abs(stats['spearman_rho'] - 0.894) < 0.001,
        "Spearman p = 0.041":         abs(stats['spearman_p'] - 0.041) < 0.005,
        "Cotton mean = 55.5":         abs(stats['cotton_mean'] - 55.53) < 0.1,
        "Cotton SD = 14.9":           abs(stats['cotton_sd'] - 14.9) < 0.5,
        "High-lignin mean = 80.2":    abs(stats['highlignin_mean'] - 80.15) < 0.1,
        "High-lignin SD = 0.5":       abs(stats['highlignin_sd'] - 0.495) < 0.1,
        "Welch p ≈ 0.10":            0.05 < stats['welch_p'] < 0.20,
        "Permutation p = 0.10":       abs(stats['perm_p'] - 0.10) < 0.01,
        "LOO min ρ ≈ 0.775":         abs(stats['loo_min_rho'] - 0.775) < 0.05,
        "Dielectric r = 0.995":       abs(stats['dielectric_r'] - 0.995) < 0.002,
        "Dielectric p = 0.005":       abs(stats['dielectric_p'] - 0.005) < 0.002,
        "Charge transfer r = 0.995":  abs(stats['ct_r'] - 0.995) < 0.002,
        "MC ratio median ≈ 1.03":    0.98 < stats['mc_ratio_median'] < 1.10,
        "MC P(ratio>1) ≈ 0.80":      0.65 < stats['mc_p_ratio_gt1'] < 0.95,
        "Hemp obs = None in all figs": stats['hemp_obs_plotted'] == False,
        "No S6 figure generated":      not os.path.exists('outputs/figures/figS6_funnel_plot.png'),
        "No S11 figure generated":     not os.path.exists('outputs/figures/figS11_xi_eff_distribution.png'),
        "All 5 main figs exist":       all(os.path.exists(f'outputs/figures/fig{i}*.png') for i in [1,2,3,4,5]),
    }
    
    print("\n" + "="*60)
    print("VERIFICATION RESULTS")
    print("="*60)
    all_pass = True
    for name, result in checks.items():
        status = "✅ PASS" if result else "❌ FAIL"
        if not result:
            all_pass = False
        print(f"  {status}  {name}")
    
    print("="*60)
    print(f"{'✅ ALL CHECKS PASSED' if all_pass else '❌ SOME CHECKS FAILED'}")
    print("="*60)
    return all_pass
```

---

## PART 8: EXECUTION ORDER

`main.py` should execute in this order:

1. Create output directories
2. Run all statistical computations → print results → save to JSON/CSV
3. Run thermodynamic Monte Carlo → save distributions
4. Run verification checklist → print PASS/FAIL
5. Generate all 5 main figures (PNG + PDF)
6. Generate all 12 supplementary figures (PNG only)
7. Generate results_summary.md
8. Print final summary: number of figures generated, any warnings

**Random seed = 42 for everything.** Set at the top of main.py:
```python
import numpy as np
np.random.seed(42)
```

---

## FINAL NOTES

- This is a real manuscript under peer review. Accuracy matters more than aesthetics, but both matter.
- Every statistical value in the figures must match the manuscript. If your computation gives a slightly different number, investigate why — do not silently round.
- The thermodynamic model predicts HIGHER retention than observed because it neglects mechanical factors (roughness, interlocking). The manuscript acknowledges this. The MODEL's value is in predicting the correct ORDERING and RATIO between fibers, not absolute percentages.
- k_detach = 0.15/cycle is a calibration parameter. If your MC gives unreasonable absolute retentions (>99% or <10%), adjust k_detach to get predictions in the 20–35% range for cotton, then keep that value fixed across all fibers.
- The cooperativity factor ξ_eff ≈ 2400 is a QUALITATIVE estimate from the multivalent binding literature. It is NOT computed from DFT energies. Do not attempt to derive it from exp(−ΔE/kT). This was the fatal error in the previous version.
