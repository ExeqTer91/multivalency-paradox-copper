DFT_GAS = {
    "methanol":     {"label": "Methanol\n(cellulose proxy)",   "dE": -45.0, "substrate": "Cellulose OH"},
    "phenol":       {"label": "Phenol\n(lignin simple)",       "dE": -17.9, "substrate": "Lignin simple OH"},
    "guaiacol":     {"label": "Guaiacol\n(lignin G-unit)",     "dE": -19.7, "substrate": "Lignin G-unit"},
    "galacturonic": {"label": "Galacturonic\n(pectin proxy)",  "dE": -58.4, "substrate": "Pectin COOH"},
}

DFT_SMD = {
    "methanol":     -25.1,
    "phenol":       -7.2,
    "guaiacol":     -11.8,
    "galacturonic": -28.7,
}

DFT_PI = {
    "phenol":   -55.2,
    "guaiacol": -43.1,
}

CHARGE_TRANSFER = {
    "methanol":     0.280,
    "phenol":       0.150,
    "guaiacol":     0.170,
    "galacturonic": 0.320,
}

CU_O_DISTANCES = {
    "methanol":     1.86,
    "phenol":       1.92,
    "guaiacol":     1.91,
    "galacturonic": 1.88,
}

META_STUDIES = [
    {"ref": "Shahidi 2018",  "substrate": "cotton",  "lignin_pct": 0.3,  "retention": 43.2, "cycles": 20, "method": "Magnetron sputtering", "cu_species": "CuI"},
    {"ref": "Subbiah 2022",  "substrate": "cotton",  "lignin_pct": 0.3,  "retention": 72.1, "cycles": 20, "method": "Sonochemical",         "cu_species": "CuI"},
    {"ref": "Tan 2022",      "substrate": "cotton",  "lignin_pct": 0.3,  "retention": 51.3, "cycles": 10, "method": "Evaporation",           "cu_species": "CuI"},
    {"ref": "Coroa 2021",    "substrate": "linen",   "lignin_pct": 3.5,  "retention": 79.8, "cycles": 20, "method": "Solution dip",          "cu_species": "γ-CuI"},
    {"ref": "Gogoi 2022",    "substrate": "jute",    "lignin_pct": 12.0, "retention": 80.5, "cycles": 20, "method": "Sonochemical",          "cu_species": "CuO NP"},
    {"ref": "Klochko 2022",  "substrate": "lyocell", "lignin_pct": 0.0,  "retention": 83.7, "cycles": 20, "method": "SILAR",                 "cu_species": "γ-CuI"},
]

FIBERS = {
    "cotton":  {"lignin_pct": 0.3,  "pectin_pct": 0.1, "crystallinity": 0.65, "obs_retention": 55.5},
    "linen":   {"lignin_pct": 3.5,  "pectin_pct": 1.5, "crystallinity": 0.50, "obs_retention": 79.8},
    "hemp":    {"lignin_pct": 6.0,  "pectin_pct": 0.9, "crystallinity": 0.55, "obs_retention": None},
    "jute":    {"lignin_pct": 12.0, "pectin_pct": 0.2, "crystallinity": 0.60, "obs_retention": 80.5},
    "lyocell": {"lignin_pct": 0.0,  "pectin_pct": 0.0, "crystallinity": 0.35, "obs_retention": 83.7},
}

KA_ITC = {
    "cellulose_OH":  1.2e2,
    "lignin_phenol": 4.1e3,
    "pectin_COOH":   8.5e3,
}

DIELECTRIC_PLAIN_WEAVE = [
    {"fiber": "PET",    "lignin_pct": 0.0,  "epsilon_r": 1.56},
    {"fiber": "Cotton", "lignin_pct": 0.3,  "epsilon_r": 3.20},
    {"fiber": "Flax",   "lignin_pct": 3.5,  "epsilon_r": 8.15},
    {"fiber": "Hemp",   "lignin_pct": 6.0,  "epsilon_r": 13.55},
]

DIELECTRIC_OUTLIER = {"fiber": "Jute", "lignin_pct": 12.0, "epsilon_r": 4.72, "weave": "twill"}
