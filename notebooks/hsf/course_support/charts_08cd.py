"""Chart layouts for 08cd_nonlinear_climate_dynamics."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_3_cubic_normal_form_fold_diagram_30(
    *, color_black, color_blue, color_green, color_red, mu, x_star
):
    "Draw 3. Cubic normal form: fold diagram."
    fig, ax = plt.subplots(figsize=(8, 7))
    (l_stable,) = ax.plot(mu, x_star[:, 0], "-", color=color_green, linewidth=2.0)
    (l_unstable,) = ax.plot(mu, x_star[:, 1], "--", color=color_red, linewidth=2.0)
    ax.plot(mu, x_star[:, 2], "-", color=color_green, linewidth=2.0)

    mu_fold_left, x_fold_left = -np.sqrt(4 / 27), np.sqrt(1 / 3)
    ax.scatter(
        [mu_fold_left],
        [x_fold_left],
        s=50,
        facecolor=color_blue,
        edgecolor=color_black,
        zorder=5,
    )
    ax.plot(
        [mu_fold_left, mu_fold_left],
        [0, x_fold_left],
        "--",
        color=color_black,
        linewidth=1.0,
    )
    ax.plot(
        [0, mu_fold_left],
        [x_fold_left, x_fold_left],
        "--",
        color=color_black,
        linewidth=1.0,
    )
    ax.annotate(
        r"$\left(-\sqrt{4/27},\,+\sqrt{1/3}\right)$",
        xy=(mu_fold_left - 0.05, x_fold_left),
        ha="right",
        va="center",
        fontsize=10,
    )

    mu_fold_right, x_fold_right = np.sqrt(4 / 27), -np.sqrt(1 / 3)
    ax.scatter(
        [mu_fold_right],
        [x_fold_right],
        s=50,
        facecolor=color_blue,
        edgecolor=color_black,
        zorder=5,
    )
    ax.plot(
        [mu_fold_right, mu_fold_right],
        [0, x_fold_right],
        "--",
        color=color_black,
        linewidth=1.0,
    )
    ax.plot(
        [0, mu_fold_right],
        [x_fold_right, x_fold_right],
        "--",
        color=color_black,
        linewidth=1.0,
    )
    ax.annotate(
        r"$\left(+\sqrt{4/27},\,-\sqrt{1/3}\right)$",
        xy=(mu_fold_right + 0.05, x_fold_right),
        ha="left",
        va="center",
        fontsize=10,
    )

    ax.set_xlabel(r"$\mu_i$")
    ax.set_ylabel(r"$x_i^\star$")
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.6, 1.6)
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.legend(
        [l_stable, l_unstable], ["Stable", "Unstable"], loc="upper left", fontsize=11
    )
    ax.set_title("Cubic tipping-element normal form: fold diagram")
    plt.tight_layout()
    plt.show()
