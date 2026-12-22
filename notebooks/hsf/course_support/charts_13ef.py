"""Chart layouts for 13ef_rating_transitions_and_climate_stress."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_6_calibrating_the_stress_multiplier_beta_to_a_target_de_26(
    *, beta_grid, color_black, color_blue, default_rate, implied_beta, target
):
    "Draw 6. Calibrating the stress multiplier `beta` to a target default-rate multiple."
    fig, ax = plt.subplots(figsize=(8.5, 6))
    ax.plot(beta_grid, 100 * default_rate[:, 1], "-", color=color_blue, linewidth=1.5)

    text_labels = ["+25%", "+50%", "+100%"]
    delta_x = [0.2, -1.5, -6.5]
    delta_y = [0.0, 0.035, -0.05]
    for i in range(3):
        ax.plot(
            [implied_beta[i], implied_beta[i]],
            [0, 100 * target[i]],
            "--",
            color=color_black,
            linewidth=1.5,
        )
        ax.plot(
            [0, implied_beta[i]],
            [100 * target[i], 100 * target[i]],
            "--",
            color=color_black,
            linewidth=1.5,
        )
        ax.text(
            implied_beta[i] + delta_x[i],
            100 * target[i] + delta_y[i],
            text_labels[i],
            fontsize=11,
        )

    ax.set_xlabel(r"$\beta_i^{\mathrm{climate}}$", fontsize=11)
    ax.set_ylabel("Default rate (in %)", fontsize=11)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_xlim(0, 10)
    ax.set_ylim(1, 2.1)
    ax.set_yticks(np.arange(1, 2.01, 0.20))
    plt.show()
