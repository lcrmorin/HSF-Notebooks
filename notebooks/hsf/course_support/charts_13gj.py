"""Chart layouts for 13gj_conditional_default_and_portfolio_distributions."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_cross_check_sampling_and_finite_portfolio_effects_at_20_47(
    *, D_bar, bin_edges, color_blue, color_red, d_grid_b, d_grid_c, n, pdf_c, pmf
):
    "Draw Cross-check: sampling and finite-portfolio effects at `ρ=20%`."
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.hist(
        100 * D_bar[:, 1],
        bins=bin_edges,
        density=True,
        color="lightgray",
        edgecolor="none",
        label="Monte Carlo (histogram, density-normalized)",
    )
    ax.plot(
        100 * d_grid_b,
        n * pmf[:, 1] / 100,
        "o",
        color=color_blue,
        markersize=3,
        label="semi-analytic PMF x n (finite n=1000)",
    )
    ax.plot(
        100 * d_grid_c,
        pdf_c[:, 1] / 100,
        "-",
        color=color_red,
        linewidth=2,
        label=r"closed-form density ($n\to\infty$)",
    )
    ax.set_xlabel("Default rate (in %)")
    ax.set_ylabel("Density (per percentage point)")
    ax.set_xlim(0, 60)
    ax.set_title(r"Default-rate distribution at $\rho=20\%$")
    ax.legend(fontsize=8)
    plt.tight_layout()
    plt.show()
