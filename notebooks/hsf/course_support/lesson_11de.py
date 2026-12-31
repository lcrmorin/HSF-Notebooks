"""Data preparation and presentation for 11de_decarbonization_mechanisms_and_results."""

import numpy as np
import pandas as pd


def plot_four_curves(
    ax, x, y, ylabel, ylim, yticks, xlim=(0, 90), xticks=None, title=None
):
    styles = [
        ("-", "#2466a0"),
        ("--", "#b33746"),
        (":", "#007569"),
        ("-.", "tab:purple"),
    ]
    labels = [
        r"$\mathcal{SC}_1$",
        r"$\mathcal{SC}_{1-2}$",
        r"$\mathcal{SC}^{up}_{1-3}$",
        r"$\mathcal{SC}_{1-3}$",
    ]
    for j, (ls, c) in enumerate(styles):
        ax.plot(100 * x, y[:, j], ls, color=c, linewidth=1.75, label=labels[j])
    ax.axvline(50, linestyle="--", color="black", linewidth=1.0)
    ax.set_xlabel(r"$\mathcal{R}$ (in %)", fontsize=11)
    ax.set_ylabel(ylabel, fontsize=11)
    ax.set_xlim(*xlim)
    ax.set_xticks(xticks if xticks is not None else range(xlim[0], xlim[1] + 1, 10))
    ax.set_ylim(*ylim)
    ax.set_yticks(yticks)
    ax.grid(True, alpha=0.3)
    ax.set_title(f"Imported frontier • {title}" if title else "Imported frontier", fontsize=12)


def read_equity_col(sheets, col_idx, *, equity_xlsx, spline_curve, x_grid90):
    ys = []
    for sh in sheets:
        df = pd.read_excel(equity_xlsx, sheet_name=sh)
        data_R = df.iloc[:, 0].to_numpy()
        data_risk = df.iloc[:, col_idx].to_numpy() / 1e4
        ys.append(spline_curve(data_R, data_risk, x_grid90, scale=1e4))
    return np.column_stack(ys)
