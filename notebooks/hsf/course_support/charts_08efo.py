"""Chart layouts for 08efo_observed_warming_emissions_and_tracking."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_3_1_annual_emissions_flows_24(*, color_blue, color_red, year, z):
    "Draw 3.1 Annual emissions flows."
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.plot(
        year,
        z("fossil_emissions_including_carbonation"),
        "-",
        color=color_blue,
        linewidth=2.0,
        label=r"$\mathcal{CE}_{\mathrm{Industry}}$",
    )
    ax.plot(
        year,
        z("land_use_change_emissions"),
        ":",
        color=color_red,
        linewidth=2.0,
        label=r"$\mathcal{CE}_{\mathrm{Land}}$",
    )
    ax.grid(True, alpha=0.3)
    ax.set_xlim(1750, 2021)
    ax.set_xticks([1750, 1800, 1850, 1900, 1950, 2000, 2021])
    ax.set_ylim(0, 40)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", fontsize=11)
    ax.set_ylabel(r"GtCO$_2$/year")
    ax.set_title("Annual CO$_2$ emissions: industry vs. land-use change")
    plt.tight_layout()
    plt.show()


def plot_3_2_cumulative_emissions_and_sinks_26(
    *,
    color_blue,
    color_green,
    color_red,
    color_violet,
    cum_fossil,
    cum_land,
    cum_land_sink,
    cum_ocean,
    year
):
    "Draw 3.2 Cumulative emissions and sinks."
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.plot(
        year,
        cum_fossil,
        "-",
        color=color_blue,
        linewidth=2.0,
        label=r"$\mathcal{CE}_{\mathrm{Industry}}$",
    )
    ax.plot(
        year,
        cum_land,
        ":",
        color=color_red,
        linewidth=2.0,
        label=r"$\mathcal{CE}_{\mathrm{Land}}$",
    )
    ax.plot(
        year,
        -cum_ocean,
        "-",
        color=color_green,
        linewidth=2.0,
        label=r"$\mathcal{CS}_{\mathrm{Ocean}}$",
    )
    ax.plot(
        year,
        -cum_land_sink,
        "--",
        color=color_violet,
        linewidth=2.0,
        label=r"$\mathcal{CS}_{\mathrm{Land}}$",
    )
    ax.grid(True, alpha=0.3)
    ax.set_xlim(1750, 2021)
    ax.set_xticks([1750, 1800, 1850, 1900, 1950, 2000, 2021])
    ax.set_ylim(-900, 1800)
    ax.set_yticks(np.arange(-900, 1801, 300))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", fontsize=11)
    ax.set_ylabel(r"Cumulative GtCO$_2$")
    ax.set_title("Cumulative CO$_2$ emissions and natural sinks since 1750")
    plt.tight_layout()
    plt.show()
