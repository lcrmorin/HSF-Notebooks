"""Chart layouts for 05e_biodiversity_pollution."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_freshwater_intensity_index_selected_countries_1961_100_29(
    *,
    color_blue,
    color_green,
    color_red,
    color_teal,
    color_violet,
    data,
    selected_country,
    sub,
    t
):
    "Draw Freshwater intensity index, selected countries (1961=100)."
    fig, ax = plt.subplots(figsize=(8, 5))
    styles = ["--", "-.", "-", "-", ":"]
    colors = [color_blue, color_red, color_teal, color_green, color_violet]
    for i, (code_, name) in enumerate(zip(selected_country, sub["Country Name"])):
        y = data[i]
        if code_ == "CHN":
            from scipy.interpolate import UnivariateSpline

            spline = UnivariateSpline(t, y, s=len(t) * 2)
            y = spline(t)
        ax.plot(
            t,
            y,
            styles[i],
            color=colors[i],
            lw=1.5,
            label=name,
            marker="o" if code_ == "CHN" else None,
            markevery=10 if code_ == "CHN" else None,
        )
    ax.set_xlim(1960, 2021)
    ax.set_ylim(30, 100)
    ax.grid(True)
    ax.legend(fontsize=9, loc="center left", bbox_to_anchor=(1.0, 0.5))
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    plt.tight_layout()
    plt.show()
