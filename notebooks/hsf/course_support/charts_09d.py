"""Chart layouts for 09d_gwp_radiative_forcing."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_2_atmospheric_decay_remaining_airborne_fraction_7(
    *, decay_CH4, decay_CO2, t_long, t_short
):
    "Draw 2. Atmospheric decay: remaining airborne fraction."
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    ax = axes[0]
    ax.plot(
        t_short,
        decay_CO2(t_short),
        "-",
        color="tab:blue",
        linewidth=1.5,
        label="Carbon dioxide",
    )
    ax.plot(
        t_short,
        decay_CH4(t_short),
        "--",
        color="tab:red",
        linewidth=1.5,
        label="Methane",
    )
    ax.set_xlim(0, 100)
    ax.set_xticks(range(0, 101, 10))
    ax.set_ylim(0, 1)
    ax.set_yticks(np.arange(0, 1.01, 0.1))
    ax.set_xlabel("t (years)")
    ax.grid(alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=10)
    ax.set_title("0-100 years (gwp2a)")

    ax = axes[1]
    ax.plot(
        t_long,
        decay_CO2(t_long),
        "-",
        color="tab:blue",
        linewidth=1.5,
        label="Carbon dioxide",
    )
    ax.plot(
        t_long, decay_CH4(t_long), "--", color="tab:red", linewidth=1.5, label="Methane"
    )
    ax.set_xlim(0, 5000)
    ax.set_xticks(range(0, 5001, 1000))
    ax.set_ylim(0, 1)
    ax.set_yticks(np.arange(0, 1.01, 0.1))
    ax.set_xlabel("t (years)")
    ax.grid(alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=10)
    ax.set_title("0-5000 years (gwp2f)")

    plt.tight_layout()
    plt.show()


def plot_4_absolute_global_warming_potential_agwp_t_11(*, t, y1, y2):
    "Draw 4. Absolute Global Warming Potential — AGWP(t)."
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    ax = axes[0]
    ax.plot(t, y1, "-", color="tab:blue", linewidth=1.5)
    ax.set_title("Carbon dioxide")
    ax.set_xlabel("t (years)")
    ax.set_ylabel(r"$\times 10^{-18}$")
    ax.set_xlim(0, 100)
    ax.set_xticks(range(0, 101, 25))
    ax.set_ylim(0, 100)
    ax.set_yticks(range(0, 101, 20))
    ax.grid(alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)

    ax = axes[1]
    ax.plot(t, y2, "--", color="tab:red", linewidth=1.5)
    ax.set_title("Methane")
    ax.set_xlabel("t (years)")
    ax.set_ylabel(r"$\times 10^{-16}$")
    ax.set_xlim(0, 100)
    ax.set_xticks(range(0, 101, 25))
    ax.set_ylim(0, 27)
    ax.set_yticks(range(0, 26, 5))
    ax.grid(alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)

    plt.tight_layout()
    plt.show()
