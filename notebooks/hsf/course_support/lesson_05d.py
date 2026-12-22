"""Data preparation and presentation for 05d_biodiversity_land_use_food_systems."""

import pandas as pd
import matplotlib.pyplot as plt

color_green = "#2ca02c"
color_red = "#d62728"


def load_long(name, *, DATA_DIR):
    df = pd.read_excel(f"{DATA_DIR}/{name}")
    df.columns = ["Code", "Item", "Year", "Value"]
    return df


def footprint_panel(
    indx_var_label, regions_4, ylim_by_index=None, *, biocapacity, eco_footprint
):
    ylim_by_index = ylim_by_index or {}
    fig, axes = plt.subplots(2, 2, figsize=(9, 7))
    for i, (ax, region) in enumerate(zip(axes.ravel(), regions_4)):
        y1 = eco_footprint[region][indx_var_label]
        y2 = biocapacity[region][indx_var_label]
        x = y1.index.values
        ax.plot(
            x, y1.values, ":", color=color_red, lw=1.5, label="Ecological footprint"
        )
        ax.plot(x, y2.values, ":", color=color_green, lw=1.5, label="Biocapacity")
        ax.fill_between(
            x,
            y1.values,
            y2.values,
            where=(y1.values > y2.values),
            color=color_red,
            alpha=0.2,
            interpolate=True,
        )
        ax.fill_between(
            x,
            y1.values,
            y2.values,
            where=(y1.values < y2.values),
            color=color_green,
            alpha=0.2,
            interpolate=True,
        )
        ax.set_title(region, fontsize=10)
        ax.set_xlim(1960, 2022)
        if i in ylim_by_index:
            ax.set_ylim(*ylim_by_index[i])
        ax.grid(axis="y")
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    axes[1, 1].legend(fontsize=9, loc="lower left")
    fig.suptitle(indx_var_label, fontsize=11)
    plt.tight_layout()
    plt.show()


def region_and_country_share(
    t,
    value_col,
    use_2015_denominator=False,
    *,
    net_change_top20,
    region_labels,
    sel_iso,
    sel_names,
):
    matched = t.reindex(sel_iso)[value_col].set_axis(sel_names)
    if use_2015_denominator:
        country_share = matched / net_change_top20.set_axis(sel_names).where(
            False
        )  # placeholder, unused per-country
    region_vals = {}
    for r in region_labels[:6]:
        m = t["Region"] == r
        region_vals[r] = t.loc[m, value_col].sum()
    region_series = pd.Series(region_vals)
    return matched, region_series
