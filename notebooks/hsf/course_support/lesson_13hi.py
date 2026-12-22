"""Data preparation and presentation for 13hi_lgd_models_and_calibration."""

import matplotlib.pyplot as plt

color_blue = "#1f77b4"
color_green = "#2ca02c"
color_red = "#d62728"
color_violet = "#ff33ff"


def plot_implied_lgd_panels(sweeps, title):
    panel_specs = [
        ("D_bar", color_blue, r"$\bar{D}$ (in %)", (0, 100), (20, 100)),
        ("rho", color_red, r"$\rho$ (in %)", (0, 100), (0, 50)),
        ("EL", color_green, "EL (in %)", (0, 10), (0, 100)),
        ("PD", color_violet, "PD (in %)", (0, 100), (0, 100)),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(9, 7))
    for ax, (key, color, xlabel, xlim, ylim) in zip(axes.flat, panel_specs):
        x, y = sweeps[key]
        ax.plot(x, y, "-", color=color, linewidth=1.5)
        ax.grid(True, alpha=0.3)
        ax.set_title(xlabel, fontsize=11)
        ax.set_ylabel("LGD (in %)")
        ax.set_xlim(xlim)
        ax.set_ylim(ylim)
    fig.suptitle(title)
    plt.tight_layout()
    plt.show()
