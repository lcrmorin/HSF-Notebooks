"""Data preparation and presentation for 08klmn_climate_scenarios_and_transition_risk."""

import numpy as np
import matplotlib.pyplot as plt

color_black = "#000000"
color_blue = "#1f77b4"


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


def plot_exceedance_band(
    struct_idx,
    colour,
    ylim,
    zero_mean_before=None,
    zero_std_before=None,
    floor_lower=False,
    *,
    cdfni,
    pchip_eval,
    temp_struct,
):
    dates = temp_struct["dates"][0, struct_idx].ravel().astype(float)
    data = 100 * temp_struct["data"][0, struct_idx]
    x_grid = np.arange(2015, 2101)

    data_p = np.column_stack(
        [pchip_eval(dates, data[:, i], x_grid) for i in range(data.shape[1])]
    )
    mean_p = data_p.mean(axis=1)
    std_p = data_p.std(axis=1, ddof=0)
    if zero_mean_before is not None:
        mean_p[x_grid < zero_mean_before] = 0
    if zero_std_before is not None:
        std_p[x_grid < zero_std_before] = 0

    fig, ax = plt.subplots(figsize=(9, 5.5))
    for p, ls, lw, alpha_fill in [(0.50, ":", 1.75, 0.7), (0.90, "--", 1.50, 0.3)]:
        z = cdfni((1 + p) / 2)
        lo, hi = mean_p - z * std_p, mean_p + z * std_p
        if floor_lower and p == 0.90:
            lo = np.maximum(lo, 0)
        ax.plot(x_grid, lo, ls, color=colour, lw=lw)
        ax.plot(x_grid, hi, ls, color=colour, lw=lw)
        ax.fill_between(
            x_grid,
            lo,
            hi,
            color=colour,
            alpha=alpha_fill,
            edgecolor="none",
            label=f"{int(p * 100)}% CI",
        )
    ax.plot([2050, 2050], [0, 100], "--", color=color_black, lw=2.0)
    ax.plot(x_grid, mean_p, "-", color=color_blue, lw=1.75)
    ax.set_ylabel("Exceedance probability (in \\%)")
    ax.set_xlim(2020, 2100)
    ax.set_ylim(*ylim)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    return mean_p, std_p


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
