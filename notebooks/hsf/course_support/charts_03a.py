"""Chart layouts for 03a_esg_risk_and_factors."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_3_1_the_efficient_frontier_and_target_return_target_vol_27(
    *, all_mu_x, all_sigma_x, mu, sigma, target_mu, target_sigma
):
    "Draw 3.1 The efficient frontier, and target-return / target-volatility portfolios."
    fig, ax = plt.subplots(figsize=(7, 5.5))
    ax.plot(100 * all_sigma_x, 100 * all_mu_x, "-", color="tab:blue", lw=1.5)
    ax.plot(
        [100 * target_sigma.volatility] * 2,
        [0, 100 * target_sigma.expected_return],
        ":",
        color="tab:red",
    )
    ax.plot(
        [0, 100 * target_sigma.volatility],
        [100 * target_sigma.expected_return] * 2,
        ":",
        color="tab:red",
    )
    ax.plot(
        [100 * target_mu.volatility] * 2,
        [0, 100 * target_mu.expected_return],
        ":",
        color="tab:green",
    )
    ax.plot(
        [0, 100 * target_mu.volatility],
        [100 * target_mu.expected_return] * 2,
        ":",
        color="tab:green",
    )
    ax.plot(
        100 * sigma,
        100 * mu,
        "+",
        color="black",
        markersize=10,
        mew=2.5,
        label="Individual assets",
    )
    ax.set_xlabel(r"$\sigma(w)$ (in %)")
    ax.set_ylabel(r"$\mu(w)$ (in %)")
    ax.set_xlim(8, 30.1)
    ax.set_ylim(4, 11)
    ax.grid(True)
    ax.legend(fontsize=9)
    plt.show()

    print(
        f"Target sigma=15%: mu={100 * target_sigma.expected_return:.2f}%, gamma={target_sigma.gamma:.3f}"
    )
    print(
        f"Target mu=9%:     sigma={100 * target_mu.volatility:.2f}%, gamma={target_mu.gamma:.3f}"
    )


def plot_3_4_the_tangency_portfolio_and_the_capital_market_line_33(
    *, SR_star, SR_sub, all_mu_x, all_sigma_x, mu_star, r, sigma_star, sub, x_line
):
    "Draw 3.4 The tangency portfolio and the capital market line."
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.plot(
        100 * all_sigma_x,
        100 * all_mu_x,
        "-",
        color="tab:blue",
        lw=1.75,
        label="Efficient frontier",
    )
    ax.plot(
        100 * x_line,
        100 * (r + SR_sub * x_line),
        "-.",
        color="tab:red",
        lw=1.75,
        label="Sub-optimal market line",
    )
    ax.plot(
        100 * x_line,
        100 * (r + SR_star * x_line),
        "--",
        color="tab:green",
        lw=1.75,
        label="Capital market line",
    )
    ax.plot(
        100 * sigma_star,
        100 * mu_star,
        "*",
        color="tab:green",
        markersize=14,
        label="Tangency portfolio $w^*$",
    )
    ax.plot(
        100 * sub.volatility,
        100 * sub.expected_return,
        "*",
        color="tab:red",
        markersize=14,
        label=r"$w^\star$ (sub-optimal)",
    )
    ax.axhline(100 * r, color="black", lw=0.8)
    ax.set_xlabel(r"$\sigma(w)$ (in %)")
    ax.set_ylabel(r"$\mu(w)$ (in %)")
    ax.set_xlim(0, 30)
    ax.set_ylim(0, 14)
    ax.grid(True)
    ax.legend(fontsize=9, loc="lower right")
    plt.show()

    print(
        f"Tangency portfolio: mu={100 * mu_star:.2f}%, sigma={100 * sigma_star:.2f}%, SR={SR_star:.3f}"
    )
