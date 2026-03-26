import matplotlib.pyplot as plt

FRONTIERS_WIDTH_CM = 17.0
FRONTIERS_WIDTH_IN = FRONTIERS_WIDTH_CM / 2.54
FRONTIERS_HALF_IN = FRONTIERS_WIDTH_IN / 2
DPI = 300

COLORS = {
    'cellulose': '#3274A1',
    'lignin':    '#8B1A1A',
    'pectin':    '#2E8B57',
    'lyocell':   '#7B68EE',
    'cotton_light': '#4A90D9',
    'highlight': '#E74C3C',
    'neutral':   '#7F8C8D',
    'smd':       '#D4726A',
    'pi_coord':  '#6AAF6A',
}

def apply_style():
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
