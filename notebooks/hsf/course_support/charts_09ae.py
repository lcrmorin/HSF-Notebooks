"""Chart layouts for 09ae_emissions_forecasts_and_carbon_budgets."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_2_fitted_trend_extrapolation_vs_re_anchoring_to_the_las_10(
    *, CE, beta, offset, t, t0, x_hat, x_ols, y_hat1, y_hat2, y_ols
):
    "Draw 2. Fitted-trend extrapolation vs. re-anchoring to the last observation."
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.plot(
        t, CE, "-o", color="tab:blue", markersize=6, linewidth=1.5, label="Observed"
    )
    ax.plot(x_ols, y_ols, "--", color="black", linewidth=1.75, label="Fitted")
    ax.axvline(2020, linestyle=":", color="black", linewidth=1.5)
    ax.plot(
        x_hat,
        y_hat1,
        "o-",
        color="tab:red",
        markersize=5,
        linewidth=1.5,
        markevery=2,
        label="OLS trend extrapolation",
    )
    ax.plot(
        x_hat,
        y_hat2,
        "-o",
        color="tab:green",
        markersize=5,
        linewidth=1.5,
        markevery=(1, 2),
        label="Re-anchored to last observation",
    )
    gap_year = 2027
    gap_bottom = beta[0] + beta[1] * (gap_year - t0)
    ax.annotate(
        "",
        xy=(gap_year, gap_bottom + offset),
        xytext=(gap_year, gap_bottom),
        arrowprops={"arrowstyle": "<->", "color": "black"},
    )
    ax.text(
        gap_year + 1,
        gap_bottom + offset / 2,
        f"Constant gap: {offset:.2f}",
        va="center",
    )
    ax.text(2008, 67.5, "In-sample", fontsize=10, color="tab:blue", fontweight="bold")
    ax.text(
        2031.5, 67.5, "Extrapolation", fontsize=10, color="tab:red", fontweight="bold"
    )
    ax.set_xticks(range(2000, 2051, 10))
    ax.set_xlim(2006, 2050)
    ax.set_ylim(0, 70)
    ax.grid(alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=10, loc="center right")
    plt.tight_layout()
    plt.show()


def plot_3_linear_vs_log_linear_exponential_trend_forecast_12(
    *, CE, t, x_hat, x_log, y_hat1, y_hat2, y_log_curve
):
    "Draw 3. Linear vs. log-linear (exponential) trend forecast."
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.plot(
        t, CE, "-o", color="tab:blue", markersize=6, linewidth=1.5, label="Observed"
    )
    ax.axvline(2020, linestyle=":", color="black", linewidth=1.5)
    ax.plot(x_log, y_log_curve, "--", color="black", linewidth=1.75, label="Fitted")
    ax.plot(
        x_hat,
        y_hat1,
        "-o",
        color="tab:red",
        markersize=5,
        linewidth=1.5,
        markevery=2,
        label="Linear trend",
    )
    ax.plot(
        x_hat,
        y_hat2,
        "--s",
        color="tab:green",
        markersize=7,
        linewidth=1.5,
        markevery=(1, 2),
        label="Log-linear trend",
    )
    ax.text(2008, 67.5, "In-sample", fontsize=10, color="tab:blue", fontweight="bold")
    ax.text(
        2031.5, 67.5, "Out-of-sample", fontsize=10, color="tab:red", fontweight="bold"
    )
    ax.set_xticks(range(2000, 2051, 10))
    ax.set_xlim(2006, 2050)
    ax.set_ylim(0, 70)
    ax.grid(alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=10, loc="center right")
    plt.tight_layout()
    plt.show()
