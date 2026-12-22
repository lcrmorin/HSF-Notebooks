"""Data preparation and presentation for 02b_scoring_methodology."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_three_curve_panel(ax, curve, title, ylabel, legend=False):
    x, y = curve[:, 0], curve[:, 1:4]
    labels = ["User score", "Optimal score", "Random score"]
    styles = ["-", "--", ":"]
    colours = ["tab:blue", "tab:green", "tab:red"]
    for i in range(3):
        ax.plot(
            x,
            y[:, i],
            styles[i],
            color=colours[i],
            lw=1.75,
            label=labels[i] if legend else None,
        )
    ax.set_title(title, fontsize=11)
    ax.set_xlabel("$x$")
    ax.set_ylabel(ylabel)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)


def load_backtesting(path):
    sheets = {}
    for name in ["Worst", "Bad", "Good", "Best"]:
        block = pd.read_excel(path, sheet_name=name, header=None, skiprows=2).to_numpy()
        sheets[name] = {"score": block[:, 0], "data": block[:, 1:9]}
    return sheets


def smoothed_metric_panel(sheets, pair, legend_labels, title, *, csaps):
    metric_titles = ["ACC", "$F_1$", "MCC", r"$\mathcal{I}(\mathbf{S}\cap Y)$"]
    x = np.linspace(-2, 2, 201)
    a, b = pair
    fig, axes = plt.subplots(2, 2, figsize=(9, 7.5))
    for j, ax in enumerate(axes.ravel()):
        for k, (name, colour, ls) in enumerate(
            zip(
                [a, a, b, b],
                ["tab:blue", "tab:red", "tab:green", "tab:purple"],
                ["-", "--", "-", "--"],
            )
        ):
            col = 2 * j + (k % 2)
            score = sheets[name]["score"]
            data = sheets[name]["data"][:, col]
            y = csaps(score, data, x, smooth=0.5)
            ax.plot(
                x,
                y,
                ls,
                color=colour,
                lw=1.75,
                label=legend_labels[k] if j == 0 else None,
            )
        ax.grid(True)
        ax.set_title(metric_titles[j], fontsize=11)
        ax.set_xlabel("$s$")
        ax.set_xlim(-2, 2)
        ax.set_ylim(0, 100)
    axes.ravel()[0].legend(fontsize=8)
    fig.suptitle(title)
    plt.tight_layout()
    plt.show()
