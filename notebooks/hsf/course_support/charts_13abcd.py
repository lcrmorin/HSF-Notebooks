"""Chart layouts for 13abcd_structural_and_jump_credit_risk."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_4_implied_drift_adjustment_for_a_pd_preserving_haircut_27(
    *, Delta_mu_A_10, Delta_mu_A_5, approx_10, color_blue, color_green, color_red, xi_t7
):
    "Draw 4. Implied drift adjustment for a PD-preserving haircut."
    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.plot(
        100 * xi_t7,
        100 * Delta_mu_A_10,
        "-",
        color=color_blue,
        linewidth=1.5,
        label="True formula ($T=10$)",
    )
    ax.plot(
        100 * xi_t7,
        100 * approx_10,
        "--",
        color=color_red,
        linewidth=1.5,
        label="Approximation ($T=10$)",
    )
    ax.plot(
        100 * xi_t7,
        100 * Delta_mu_A_5,
        ":",
        color=color_green,
        linewidth=2.0,
        label="$T=5$",
    )

    ax.set_xlabel(r"$\xi(t)$ (in %)", fontsize=12)
    ax.set_ylabel(r"$\Delta \mu_A^{\star}(t)$ (in %)", fontsize=12)
    ax.legend(fontsize=10, loc="upper left")
    ax.grid(True, alpha=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_xlim(0, 100)
    ax.set_xticks(range(0, 101, 10))
    ax.set_ylim(0, 20)
    ax.set_yticks(range(0, 21, 5))
    plt.show()
