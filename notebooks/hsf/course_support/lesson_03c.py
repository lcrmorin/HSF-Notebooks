"""Data preparation and presentation for 03c_performance_measurement."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_equity_alpha(xlsx_name, xlim, title, *, DATA_DIR):
    eq = pd.read_excel(f"{DATA_DIR}/{xlsx_name}", sheet_name="Alpha")
    eq = eq.rename(columns={eq.columns[0]: "Year"}).dropna(subset=["Year"])
    year = eq["Year"].values
    cols = list(eq.columns[1:])

    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.axhline(0, color="black", linewidth=1)
    markers = ["d", "p", "h", "s", "o", "v", "d", "p", "^", "s"]
    colors = plt.cm.tab10.colors
    for i, col in enumerate(cols):
        ax.plot(
            year,
            eq[col].values,
            markers[i % len(markers)],
            color=colors[i % len(colors)],
            markersize=8,
            label=col,
        )

    ax.set_xlim(*xlim)
    ax.set_ylabel("Annual alpha (bps)")
    ax.set_title(title)
    ax.grid(axis="y")
    ax.legend(fontsize=7, loc="upper left", bbox_to_anchor=(1.02, 1.0))
    plt.tight_layout()
    plt.show()


def plot_lasso_paths(tau, betas, title):
    fig, ax = plt.subplots(figsize=(7, 5.5))
    colors = {
        "Value": "tab:blue",
        "Momentum": "tab:red",
        "Low Vol": "tab:purple",
        "Quality": "tab:orange",
        "ESG": "tab:green",
    }
    styles = {
        "Value": "-",
        "Momentum": "--",
        "Low Vol": "-.",
        "Quality": "--",
        "ESG": "-",
    }
    for name, y in betas.items():
        ax.plot(
            100 * tau,
            100 * np.clip(y, 0, None),
            styles[name],
            color=colors[name],
            linewidth=1.75,
        )
        ax.annotate(
            name,
            (100 * tau[-1], 100 * y[-1]),
            color=colors[name],
            fontsize=11,
            fontweight="bold",
            xytext=(5, 0),
            textcoords="offset points",
        )

    ax.axhline(0, color="black", linewidth=1)
    ax.set_xlabel("Factor intensity (%)")
    ax.set_ylabel(r"$\hat{\beta}$ (%)")
    ax.set_xlim(0, 120)
    ax.set_title(title)
    ax.grid(axis="y")
    plt.tight_layout()
    plt.show()


def quintile_fit_plot(
    ax,
    data,
    labels,
    degree=(2, 2),
    colors=("tab:red", "tab:blue"),
    period_labels=("2010-2013", "2014-2017"),
):
    q = np.arange(1, 6)
    s = np.linspace(1, 5, 41)
    for j in range(2):
        fit = np.polyval(np.polyfit(q, data[:, j], degree[j]), s)
        ax.plot(s, fit, "--", color=colors[j], linewidth=1.75, label=period_labels[j])
        ax.plot(q, data[:, j], "d", color=colors[j], markeredgecolor="k", markersize=10)
        for qi, v in zip(q, data[:, j]):
            ax.annotate(
                f"${v:.1f}\\%$",
                (qi, v),
                textcoords="offset points",
                xytext=(6, 8 if j == 0 else -14),
                fontsize=9,
            )
    ax.set_xticks(q)
    ax.set_xticklabels([f"$Q_{i}$" for i in range(1, 6)])
    ax.set_xlabel("Sorted portfolio")
    ax.set_ylabel("Return (%)")
    ax.legend(fontsize=8)
