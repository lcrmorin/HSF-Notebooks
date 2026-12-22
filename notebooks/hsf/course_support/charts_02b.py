"""Chart layouts for 02b_scoring_methodology."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_11_the_lorenz_gini_curve_illustrated_30(
    *, lorenz, perfect_concentration, perfect_equality, x
):
    "Draw 11. The Lorenz/Gini curve, illustrated."
    fig, ax = plt.subplots(figsize=(6.5, 6))
    ax.plot(
        100 * x,
        100 * perfect_equality,
        "--",
        color="tab:green",
        lw=2.0,
        label="Perfect equality",
    )
    ax.plot(100 * x, 100 * lorenz, "-", color="tab:blue", lw=2.0, label="Lorenz curve")
    ax.plot(
        100 * x,
        100 * perfect_concentration,
        ":",
        color="tab:red",
        lw=2.0,
        label="Perfect concentration",
    )
    ax.fill(
        np.concatenate([100 * x, 100 * x[::-1]]),
        np.concatenate([100 * perfect_equality, 100 * lorenz[::-1]]),
        color="tab:green",
        alpha=0.2,
    )
    ax.fill(
        np.concatenate([100 * x, 100 * x[::-1]]),
        np.concatenate([100 * lorenz, 100 * perfect_concentration[::-1]]),
        color="tab:red",
        alpha=0.2,
    )
    ax.set_xlabel("$x$ (in %)")
    ax.set_ylabel("$y$ (in %)")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.legend(loc="upper left", fontsize=10)
    plt.show()
