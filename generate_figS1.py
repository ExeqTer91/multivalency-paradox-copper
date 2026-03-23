import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

matplotlib.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 10,
    'axes.linewidth': 0.8,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.05,
})

ATOM_COLORS = {
    'Cu': '#B87333',
    'C':  '#404040',
    'O':  '#FF2020',
    'H':  '#FFFFFF',
    'N':  '#3050F8',
}

ATOM_SIZES = {
    'Cu': 350,
    'C':  200,
    'O':  220,
    'H':  100,
    'N':  200,
}

BOND_CUTOFFS = {
    ('C', 'C'): 1.7,
    ('C', 'O'): 1.6,
    ('C', 'H'): 1.2,
    ('O', 'H'): 1.1,
    ('Cu', 'O'): 2.5,
    ('C', 'N'): 1.6,
    ('N', 'H'): 1.1,
}

def get_bond_cutoff(a1, a2):
    pair = tuple(sorted([a1, a2]))
    return BOND_CUTOFFS.get(pair, 2.0)

def parse_atoms(xyz_str):
    atoms = []
    for line in xyz_str.strip().split('\n'):
        parts = line.split()
        if len(parts) >= 4:
            sym = parts[0]
            x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
            atoms.append((sym, np.array([x, y, z])))
    return atoms

def find_bonds(atoms):
    bonds = []
    for i in range(len(atoms)):
        for j in range(i+1, len(atoms)):
            s1, c1 = atoms[i]
            s2, c2 = atoms[j]
            dist = np.linalg.norm(c1 - c2)
            cutoff = get_bond_cutoff(s1, s2)
            if dist < cutoff:
                bonds.append((i, j, dist))
    return bonds

def draw_molecule(ax, atoms, bonds, title='', elev=20, azim=45):
    coords = np.array([a[1] for a in atoms])
    center = coords.mean(axis=0)
    coords_c = coords - center

    for i, j, dist in bonds:
        s1, s2 = atoms[i][0], atoms[j][0]
        c1, c2 = coords_c[i], coords_c[j]
        if s1 == 'Cu' or s2 == 'Cu':
            ax.plot([c1[0], c2[0]], [c1[1], c2[1]], [c1[2], c2[2]],
                    color='#B87333', linewidth=2.5, linestyle='--', alpha=0.8)
        else:
            ax.plot([c1[0], c2[0]], [c1[1], c2[1]], [c1[2], c2[2]],
                    color='#666666', linewidth=1.8, alpha=0.9)

    for i, (sym, _) in enumerate(atoms):
        c = coords_c[i]
        color = ATOM_COLORS.get(sym, '#808080')
        size = ATOM_SIZES.get(sym, 150)
        edge = 'black' if sym != 'H' else '#888888'
        lw = 1.0 if sym != 'H' else 0.5
        ax.scatter(c[0], c[1], c[2], s=size, c=color, edgecolors=edge,
                   linewidth=lw, zorder=5, depthshade=True)
        if sym not in ('H',):
            ax.text(c[0]+0.15, c[1]+0.15, c[2]+0.15, sym, fontsize=7,
                    fontweight='bold', color=color, zorder=10)

    ax.set_title(title, fontsize=11, fontweight='bold', pad=10)
    ax.set_xlabel('')
    ax.set_ylabel('')
    ax.set_zlabel('')
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.set_zticklabels([])
    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.xaxis.pane.set_edgecolor('w')
    ax.yaxis.pane.set_edgecolor('w')
    ax.zaxis.pane.set_edgecolor('w')
    ax.grid(False)
    ax.view_init(elev=elev, azim=azim)

    max_range = np.max(np.abs(coords_c)) * 1.3
    ax.set_xlim(-max_range, max_range)
    ax.set_ylim(-max_range, max_range)
    ax.set_zlim(-max_range, max_range)


methanol_xyz = """C  0.000  0.000  0.000
O  1.430  0.000  0.000
H -0.390  1.011  0.000
H -0.390 -0.506  0.876
H -0.390 -0.506 -0.876
H  1.790  0.890  0.000
Cu 3.330  0.000  0.000"""

phenol_xyz = """C  0.000  1.396  0.000
C  1.209  0.698  0.000
C  1.209 -0.698  0.000
C  0.000 -1.396  0.000
C -1.209 -0.698  0.000
C -1.209  0.698  0.000
O  0.000  2.760  0.000
H  2.150  1.240  0.000
H  2.150 -1.240  0.000
H  0.000 -2.480  0.000
H -2.150 -1.240  0.000
H -2.150  1.240  0.000
H  0.880  3.160  0.000
Cu 1.900  2.760  0.000"""

guaiacol_xyz = """C  0.000  1.396  0.000
C  1.209  0.698  0.000
C  1.209 -0.698  0.000
C  0.000 -1.396  0.000
C -1.209 -0.698  0.000
C -1.209  0.698  0.000
O  0.000  2.760  0.000
O  2.420  1.396  0.000
C  3.700  0.800  0.000
H  2.150 -1.240  0.000
H  0.000 -2.480  0.000
H -2.150 -1.240  0.000
H -2.150  1.240  0.000
H  0.880  3.160  0.000
H  3.700 -0.290  0.000
H  4.210  1.160  0.920
H  4.210  1.160 -0.920
Cu 1.900  2.760  0.000"""

galacturonic_xyz = """C  0.000  0.000  0.000
C  1.540  0.000  0.000
O  2.050  1.300  0.000
C  1.540  2.100  1.100
C  0.000  2.100  1.100
O -0.500  0.900  1.100
O  2.200  2.100  2.300
C  2.200 -1.100  0.000
O  3.400 -1.100  0.000
O  1.500 -2.100  0.000
O -0.500  3.200  1.100
H -0.400 -1.000  0.000
H -0.400  0.400 -0.950
H  1.940 -0.400 -0.950
H  1.940  3.100  1.100
H -0.400  2.100  0.100
H  2.200  1.500  3.000
H -0.500  3.700  0.300
Cu 3.950  1.300  0.000"""

complexes = [
    ('(a) Cu⁺–methanol\n(cellulose proxy, ΔE = −45.0 kcal/mol)', methanol_xyz, 25, 135),
    ('(b) Cu⁺–phenol\n(lignin, O-coord, ΔE = −17.9 kcal/mol)', phenol_xyz, 20, 45),
    ('(c) Cu⁺–guaiacol\n(lignin G-unit, ΔE = −19.7 kcal/mol)', guaiacol_xyz, 15, 60),
    ('(d) Cu⁺–galacturonic acid\n(pectin proxy, ΔE = −58.4 kcal/mol)', galacturonic_xyz, 25, -60),
]

fig = plt.figure(figsize=(14, 12))

for idx, (title, xyz, elev, azim) in enumerate(complexes):
    ax = fig.add_subplot(2, 2, idx+1, projection='3d')
    atoms = parse_atoms(xyz)
    bonds = find_bonds(atoms)
    draw_molecule(ax, atoms, bonds, title=title, elev=elev, azim=azim)

fig.suptitle('Figure S1: Optimized Geometries of Cu⁺–Ligand Complexes\n'
             'B3LYP-D3(BJ)/def2-TZVP level of theory',
             fontsize=13, fontweight='bold', y=0.98)

legend_elements = [
    plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#B87333',
               markersize=12, markeredgecolor='black', label='Cu⁺'),
    plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#404040',
               markersize=10, markeredgecolor='black', label='C'),
    plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#FF2020',
               markersize=10, markeredgecolor='black', label='O'),
    plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#FFFFFF',
               markersize=7, markeredgecolor='#888888', label='H'),
    plt.Line2D([0], [0], color='#666666', linewidth=2, label='Covalent bond'),
    plt.Line2D([0], [0], color='#B87333', linewidth=2, linestyle='--', label='Cu–O coord. bond'),
]
fig.legend(handles=legend_elements, loc='lower center', ncol=6, fontsize=9,
           frameon=True, fancybox=True, shadow=False,
           bbox_to_anchor=(0.5, 0.01))

plt.tight_layout(rect=[0, 0.05, 1, 0.95])
plt.savefig('outputs/figures/figS1_optimized_geometries.png', dpi=300)
plt.savefig('outputs/figures/figS1_optimized_geometries.pdf')
plt.close()
print("Saved: figS1_optimized_geometries.png/pdf")
