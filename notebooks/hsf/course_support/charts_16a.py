"""Chart layouts for 16a_chap2_esg_scoring."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_esg_bucket_transition_and_turnover_matrices_34(
    *, color_blue, color_green, color_red, sigma_grid, to_i
):
    "Draw ESG-bucket transition and turnover matrices."
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(
        100 * sigma_grid,
        100 * to_i[:, 0],
        "-",
        color=color_blue,
        linewidth=2.0,
        label="Question 3.a ($s_1$)",
    )
    ax.plot(
        100 * sigma_grid,
        100 * to_i[:, 1],
        "--",
        color=color_red,
        linewidth=2.0,
        label="Question 3.b ($s_2$)",
    )
    ax.plot(
        100 * sigma_grid,
        100 * to_i[:, 2],
        ":",
        color=color_green,
        linewidth=2.0,
        label="Question 3.c ($s_3$)",
    )
    ax.set_xlabel("$\\sigma$ (in %)")
    ax.set_ylabel("Turnover (in %)")
    ax.set_xlim(0, 25)
    ax.set_ylim(0, 20)
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.show()
