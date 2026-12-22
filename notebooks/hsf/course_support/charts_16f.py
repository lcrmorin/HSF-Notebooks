"""Chart layouts for 16f_chap11_carbon_portfolio_optimization."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_full_sweep_and_diagrams_27(*, color_blue, color_red, stat1, stat2):
    "Draw Full sweep and diagrams."
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(
        -100 * stat1[:, 2],
        1e4 * stat1[:, 1] / 100,
        "-",
        color=color_blue,
        lw=1.5,
        label=r"$\mathcal{SC}_{1-2}$",
    )
    ax.plot(
        -100 * stat2[:, 2],
        1e4 * stat2[:, 1] / 100,
        "--",
        color=color_red,
        lw=1.5,
        label=r"$\mathcal{SC}_{1-3}$",
    )
    ax.set_xlabel(r"$\mathcal{R}$ (in %)")
    ax.set_ylabel(r"$\sigma(x \mid b)$ (in %)")
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 8)
    ax.grid(True, alpha=0.3)
    ax.legend()
    plt.tight_layout()
    plt.show()


def plot_full_sweep_and_diagrams_28(
    *, color_blue, color_red, stat1, stat2, x1_path, x2_path
):
    "Draw Full sweep and diagrams."
    fig, axes = plt.subplots(2, 4, figsize=(16, 7))
    for i, ax in enumerate(axes.flat):
        ax.plot(
            -100 * stat1[:, 2],
            100 * x1_path[i, :],
            "-",
            color=color_blue,
            lw=1.5,
            label=r"$\mathcal{SC}_{1-2}$",
        )
        ax.plot(
            -100 * stat2[:, 2],
            100 * x2_path[i, :],
            "--",
            color=color_red,
            lw=1.5,
            label=r"$\mathcal{SC}_{1-3}$",
        )
        ax.set_title(f"Asset #{i + 1}", fontsize=10)
        ax.set_xlabel(r"$\mathcal{R}$ (in %)", fontsize=9)
        ax.set_xlim(0, 100)
        ax.grid(True, alpha=0.3)
    axes.flat[0].legend(fontsize=9)
    plt.tight_layout()
    plt.show()
