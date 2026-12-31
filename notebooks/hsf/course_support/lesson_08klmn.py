"""Data preparation and presentation for 08klmn_climate_scenarios_and_transition_risk."""

import numpy as np
import matplotlib.pyplot as plt

color_black = "#000000"
color_blue = "#2466a0"


def plot_iamc15_spaghetti(name, ylim, *, DATA_DIR, pchip_eval, sio):
    d = sio.loadmat(f"{DATA_DIR}/{name}.mat")
    dates = d["dates"][:, 0].astype(float)
    emissions = d["emissions"] / 1e3
    x_grid = np.arange(2010, 2101)

    fig, ax = plt.subplots(figsize=(9, 5.5))
    for i in range(emissions.shape[1]):
        y = pchip_eval(dates, emissions[:, i], x_grid)
        ax.plot(x_grid, y, "-", lw=0.75)
    ax.plot([2050, 2050], ylim, "--", color=color_black, lw=2.0)
    ax.set_xlim(2010, 2100)
    ax.set_ylim(*ylim)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    return dates, emissions


def plot_scenario_ranges(band, title, unit):
    fig, (ax, counts) = plt.subplots(
        2, 1, sharex=True, figsize=(9, 5), height_ratios=[4, 1], constrained_layout=True
    )
    x = band.index
    for low, high, shade, label in [
        (0.05, 0.95, "#c8e8e4", "Central 90%"),
        (0.25, 0.75, "#64b9ad", "Central 50%"),
    ]:
        ax.fill_between(x, band[low], band[high], color=shade, label=label)
    ax.plot(x, band[0.5], color="#143e5d", lw=2, label="Median")
    ax.set(title=title, ylabel=unit)
    ax.grid(axis="y", alpha=0.2)
    ax.legend(ncols=3, frameon=False, loc="best")
    counts.step(x, band["count"], where="mid", color="#143e5d")
    counts.set(xlabel="Scenario year", ylabel="Paths", ylim=(0, 1.1 * band["count"].max()))
    plt.show()


def plot_ssp_panel(
    ax,
    varname,
    scale,
    title,
    ylim,
    xlim=(2010, 2100),
    scale_first_observation=False,
    x_step=1,
    legend=False,
    *,
    PchipInterpolator,
    SSP_COLORS,
    SSP_LABELS,
    SSP_STYLES,
    SSP_WIDTHS,
    d_ssp,
    get_sheet_order,
):
    buf = d_ssp[varname][0, 0]
    dates = buf["dates"].ravel().astype(float)
    data = buf["data"] / scale
    orders = get_sheet_order(varname)

    if scale_first_observation:
        m = data[0, :].mean()
        data = data / data[0, :] * m

    x = np.arange(dates[0], 2100 + x_step / 2, x_step)
    for i in range(5):
        col = data[:, orders[i]]
        mask = ~np.isnan(
            col
        )  # a few sheets (Growth, Growth_Africa, Growth_Asia) carry a
        # trailing NaN row (date=2100, all 5 columns at once) -- drop it per-column
        # before interpolating.
        y = PchipInterpolator(dates[mask], col[mask])(x)
        ax.plot(
            x,
            y,
            SSP_STYLES[i],
            color=SSP_COLORS[i],
            lw=SSP_WIDTHS[i],
            label=SSP_LABELS[i],
        )
    if title:
        ax.set_title(title, fontsize=11)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.grid(True, alpha=0.3)
    if legend:
        ax.legend(fontsize=9)
    return dates, data, orders


def plot_ngfs_country_panel(
    region_name,
    *,
    COLORS_3,
    PANEL_OVERRIDES,
    PchipInterpolator,
    SCENARIOS_3,
    STYLES_3,
    TITLES_6,
    VARIABLES_6,
    WIDTHS_3,
    YEAR_COLS_ECON,
    econ,
):
    x = np.arange(2022, 2050 + 0.05, 0.1)
    fig, axes = plt.subplots(2, 3, figsize=(13, 7.5))
    for j, (var, title) in enumerate(zip(VARIABLES_6, TITLES_6)):
        ax = axes[j // 3, j % 3]
        for i, s in enumerate(SCENARIOS_3):
            rows = econ[
                (econ.region == region_name)
                & (econ.scenario2 == s)
                & (econ.variable2 == var)
            ]
            assert len(rows) == 1, (region_name, s, var, len(rows))
            data_y = rows[YEAR_COLS_ECON].iloc[0].to_numpy(dtype=float)
            data_x = np.array([int(c) for c in YEAR_COLS_ECON], dtype=float)
            y = PchipInterpolator(data_x, data_y)(x)
            ax.plot(x, y, STYLES_3[i], color=COLORS_3[i], lw=WIDTHS_3[i], label=s)
        ax.set_title(title, fontsize=11)
        ax.set_xlim(2020, 2050)
        ax.set_xticks([2020, 2030, 2040, 2050])
        ax.set_xticklabels(["2020", "30", "40", "50"])
        override = PANEL_OVERRIDES.get(region_name, {}).get(j)
        if override:
            ylim, yticks = override
            ax.set_ylim(*ylim)
            if yticks is not None:
                ax.set_yticks(yticks)
        ax.grid(True, alpha=0.3)
    axes[0, 0].legend(fontsize=9, loc="lower left")
    fig.suptitle(region_name, fontsize=13)
    plt.tight_layout()
    plt.show()
