"""Data preparation and presentation for 08hij_dice_calibration_dynamics_and_scenarios."""

import numpy as np
import matplotlib.pyplot as plt

color_blue = "#1f77b4"
color_green = "#2ca02c"
color_red = "#d62728"


def load_dice_run(name, *, RESULTS_DIR, sio):
    d = sio.loadmat(f"{RESULTS_DIR}/{name}.mat")
    sd = d["SaveData"]
    years = sd["years"][0, 0].ravel().astype(float)
    T_AT = sd["TATM"][0, 0].ravel()
    CE = sd["Emissions"][0, 0].ravel()
    CE = CE / CE[0] * 36.91
    SCC = np.concatenate([[np.nan], sd["SCC"][0, 0].ravel()])
    mu = np.concatenate([[np.nan], sd["miu"][0, 0].ravel()])
    return years, mu, T_AT, CE, SCC


def plot_dice_run(name, tatm_ylim, *, _packr_pchip, color_violet, RESULTS_DIR, sio):
    years, mu, T_AT, CE, SCC = load_dice_run(name, RESULTS_DIR=RESULTS_DIR, sio=sio)
    data = [mu, T_AT, CE, SCC]
    titles = [
        r"$\mu(t)$",
        r"$\mathcal{T}_{\mathrm{AT}}(t)$ (in $^\circ$C)",
        r"$\mathcal{CE}(t)$ (in GtCO$_2$e)",
        r"SCC$(t)$ (in \$/tCO$_2$)",
    ]
    colours = [color_blue, color_red, color_green, color_violet]
    x_grid = np.arange(2010, 2111)

    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    for i, ax in enumerate(axes.flat):
        x, y = _packr_pchip(years, data[i], x_grid)
        ax.plot(x, y, "-", color=colours[i], lw=1.75)
        ax.set_title(titles[i], fontsize=12)
        ax.set_xlim(2010, 2110)
        ax.grid(True, alpha=0.3)
        if i == 0:
            ax.set_ylim(0, 1.0)
        if i == 1:
            ax.set_ylim(*tatm_ylim)
    plt.tight_layout()
    plt.show()
    return years, mu, T_AT, CE, SCC
