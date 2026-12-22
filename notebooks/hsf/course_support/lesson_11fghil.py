"""Data preparation and presentation for 11fghil_net_zero_pathways_portfolios_and_risk."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def pathway_benchmarks(*, csaps):
    year_global = np.array(
        [
            2010,
            2011,
            2012,
            2013,
            2014,
            2015,
            2016,
            2017,
            2018,
            2019,
            2020,
            2025,
            2030,
            2035,
            2040,
            2045,
            2050,
        ]
    )
    gross = np.array(
        [
            32.20,
            33.30,
            33.70,
            34.40,
            34.50,
            34.50,
            34.50,
            35.00,
            35.90,
            35.90,
            33.90,
            30.30,
            21.50,
            13.70,
            7.77,
            4.30,
            1.94,
        ]
    )
    idx2020 = np.where(year_global == 2020)[0][0]
    data_norm = 100 * gross / gross[idx2020]

    t = np.arange(2020, 2051)
    y = csaps(year_global, data_norm, t, smooth=0.1)
    y_IEA = 100 * y / y[0]

    t0 = 2020
    y_CTB = 100 * ((1 - 0.07) ** (t - t0) * (1 - 0.30))
    y_PAB = 100 * ((1 - 0.07) ** (t - t0) * (1 - 0.50))

    year_nz = np.array([2020, 2025, 2030, 2035, 2040, 2045, 2050])
    data_nz = 100 - np.array([10, 30, 50, 70, 90, 95, 100])
    y_NZAOA = csaps(year_nz, data_nz, t, smooth=0.5)

    return t, y_IEA, y_NZAOA, y_CTB, y_PAB


def plot_scope_grid(
    x,
    y_by_scope,
    ylabel,
    ylims,
    *,
    PATHWAY_COLORS,
    PATHWAY_LABELS,
    PATHWAY_STYLES,
    SCOPE_TITLES,
):
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    for ax, y, title, ylim in zip(axes.flat, y_by_scope, SCOPE_TITLES, ylims):
        for i in range(4):
            ax.plot(
                x,
                y[:, i],
                PATHWAY_STYLES[i],
                color=PATHWAY_COLORS[i],
                lw=2,
                label=PATHWAY_LABELS[i],
            )
        ax.set_xlim(2020, 2035)
        ax.set_xticks(range(2020, 2036, 5))
        if ylim is not None:
            ax.set_ylim(*ylim)
        ax.set_title(title)
        ax.set_xlabel("$t$")
        ax.set_ylabel(ylabel)
        ax.grid(True, alpha=0.3)
    axes.flat[-1].legend(
        labels=PATHWAY_LABELS[::-1],
        handles=axes.flat[-1].get_lines()[::-1],
        fontsize=8,
        loc="lower right",
    )
    fig.tight_layout()
    plt.show()


def plot_barahhou_te(
    mat_name,
    ylims,
    yticks_step,
    title,
    *,
    DATA_DIR,
    SCOPE_TITLES,
    sio,
    smoothing_spline_curve,
):
    mat = sio.loadmat(f"{DATA_DIR}/{mat_name}.mat")
    t_data = mat["t"].ravel().astype(float)
    sigma_w = mat["sigma_w"]  # (nT, 8) = 4 scopes x [CTB, PAB]

    x_grid = np.arange(2021, 2050 + 1e-9, 0.1)
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    for scope, ax in enumerate(axes.flat):
        data = sigma_w[:, 2 * scope : 2 * scope + 2]
        y_ctb = smoothing_spline_curve(t_data, data[:, 0], x_grid, p=0.9, scale=1e4)
        y_pab = smoothing_spline_curve(t_data, data[:, 1], x_grid, p=0.9, scale=1e4)
        ax.plot(x_grid, y_ctb, "-", color="tab:blue", lw=2, label="CTB")
        ax.plot(x_grid, y_pab, "--", color="tab:red", lw=2, label="PAB")
        ax.set_xlim(2020, 2050)
        ax.set_ylim(*ylims[scope])
        ax.set_yticks(np.arange(0, ylims[scope][1] + 1e-9, yticks_step[scope]))
        ax.set_title(SCOPE_TITLES[scope])
        ax.set_xlabel("$t$")
        ax.set_ylabel(r"$\sigma(w\mid b)$ (in bps)")
        ax.grid(True, alpha=0.3)
    axes.flat[-1].legend(fontsize=9, loc="lower right")
    fig.suptitle(title)
    fig.tight_layout()
    plt.show()


def plot_barahhou_gap(
    mat_name,
    ylims,
    yticks_step,
    title,
    *,
    DATA_DIR,
    SCOPE_TITLES,
    sio,
    smoothing_spline_curve,
):
    mat = sio.loadmat(f"{DATA_DIR}/{mat_name}.mat")
    t_data = mat["t"].ravel().astype(float)
    sigma_w = mat["sigma_w"]

    x_grid = np.arange(2021, 2050 + 1e-9, 0.1)
    window = (x_grid >= 2022) & (x_grid <= 2030)
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    for scope, ax in enumerate(axes.flat):
        data = sigma_w[:, 2 * scope : 2 * scope + 2]
        y1 = smoothing_spline_curve(t_data, data[:, 0], x_grid, p=0.9, scale=1e4)
        y2 = smoothing_spline_curve(t_data, data[:, 1], x_grid, p=0.9, scale=1e4)
        ax.plot(x_grid, y1, "-", color="tab:blue", lw=2, label="Decarbonization")
        ax.plot(x_grid, y2, "--", color="tab:green", lw=2, label="Transition")
        valid = ~np.isnan(y1) & ~np.isnan(y2)
        ax.fill_between(
            x_grid[valid], y1[valid], y2[valid], color="tab:green", alpha=0.2
        )
        ax.set_xlim(2020, 2050)
        ax.set_ylim(*ylims[scope])
        ax.set_yticks(np.arange(0, ylims[scope][1] + 1e-9, yticks_step[scope]))
        ax.set_title(SCOPE_TITLES[scope])
        ax.set_xlabel("$t$")
        ax.set_ylabel(r"$\sigma(w\mid b)$ (in bps)")
        ax.grid(True, alpha=0.3)
        gap = np.nanmean((y2 - y1)[window])
        print(
            f"{title}, {SCOPE_TITLES[scope]}: mean(Transition - Decarbonization), 2022-2030 = {gap:.4f} bps"
        )
    axes.flat[-1].legend(fontsize=8, loc="lower right")
    fig.suptitle(title)
    fig.tight_layout()
    plt.show()


def read_barahhou_sector_block(xlsx_path, sheet, scope):
    raw = pd.read_excel(xlsx_path, sheet_name=sheet, header=None)
    years = raw.iloc[0, 2:32].astype(float).values
    sector_names = raw.iloc[1:12, 1].values
    n_sector = len(sector_names)
    row0 = 1 + (scope - 1) * n_sector
    data = (
        raw.iloc[row0 : row0 + n_sector, 2:32].astype(float).values
    )  # (n_sector, n_years)
    return years, sector_names, data


def spider_plot(
    ax,
    data,
    ax_max,
    labels,
    colors,
    linestyles,
    shaded_idx=None,
    shaded_color=None,
    *,
    LABEL_DELTA,
):
    n_sector = data.shape[1]
    angles = np.pi / 2 - 2 * np.pi * np.arange(n_sector) / n_sector

    for r in (0.25, 0.5, 0.75, 1.0):
        xs, ys = r * np.cos(angles), r * np.sin(angles)
        ax.plot(
            np.append(xs, xs[0]),
            np.append(ys, ys[0]),
            color=(0.9, 0.9, 0.9),
            lw=1,
            zorder=1,
        )
    for a in angles:
        ax.plot([0, np.cos(a)], [0, np.sin(a)], color=(0.9, 0.9, 0.9), lw=1, zorder=1)

    norm = data / ax_max[None, :]
    if shaded_idx is not None:
        i0, i1 = shaded_idx
        xs = np.concatenate(
            [norm[i0] * np.cos(angles), (norm[i1] * np.cos(angles))[::-1]]
        )
        ys = np.concatenate(
            [norm[i0] * np.sin(angles), (norm[i1] * np.sin(angles))[::-1]]
        )
        ax.fill(xs, ys, color=shaded_color, alpha=0.1, zorder=2)

    for k in range(data.shape[0]):
        xs, ys = norm[k] * np.cos(angles), norm[k] * np.sin(angles)
        ax.plot(
            np.append(xs, xs[0]),
            np.append(ys, ys[0]),
            linestyles[k],
            color=colors[k],
            lw=2,
            zorder=3,
        )

    for i, a in enumerate(angles):
        x, y = (
            1.15 * np.cos(a) + LABEL_DELTA[i, 0],
            1.15 * np.sin(a) + LABEL_DELTA[i, 1],
        )
        ax.text(x, y, labels[i], ha="center", va="center", fontsize=9)

    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.6, 1.6)
    ax.set_aspect("equal")
    ax.axis("off")


def plot_barahhou_glide(
    xlsx_name,
    ylims,
    yticks_step,
    tol,
    ylabel,
    scale,
    x_cutoff,
    title,
    *,
    DATA_DIR,
    SCOPE_TITLES,
    smoothing_spline_curve,
):
    df = pd.read_excel(f"{DATA_DIR}/{xlsx_name}.xlsx", sheet_name="Sheet1")
    data_R = df.iloc[:, 0].values / 100.0
    data_Risk = df.iloc[:, 1:5].values / (100.0 if scale == 1e2 else 1.0)

    t0 = 2021
    t = np.concatenate([[2021], np.arange(2022, 2050 + 1e-9, 0.1)])
    R_CTB = 1 - (1 - 0.30) * (1 - 0.07) ** (t - t0 - 1)
    R_PAB = 1 - (1 - 0.50) * (1 - 0.07) ** (t - t0 - 1)
    R_CTB[0], R_PAB[0] = 0.0, 0.0

    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    for scope, ax in enumerate(axes.flat):
        x_fit, y_fit = data_R, data_Risk[:, scope]
        if x_cutoff is not None:
            m = x_fit <= x_cutoff
            x_fit, y_fit = x_fit[m], y_fit[m]
        y_ctb = smoothing_spline_curve(x_fit, y_fit, R_CTB, p=1 - tol, scale=scale)
        y_pab = smoothing_spline_curve(x_fit, y_fit, R_PAB, p=1 - tol, scale=scale)
        ax.plot(t, y_ctb, "-", color="tab:blue", lw=2, label="CTB")
        ax.plot(t, y_pab, "--", color="tab:red", lw=2, label="PAB")
        ax.set_xlim(2020, 2050)
        if ylims[scope] is not None:
            ax.set_ylim(*ylims[scope])
            ax.set_yticks(np.arange(0, ylims[scope][1] + 1e-9, yticks_step[scope]))
        ax.set_title(SCOPE_TITLES[scope])
        ax.set_xlabel("$t$")
        ax.set_ylabel(ylabel)
        ax.grid(True, alpha=0.3)
    axes.flat[-1].legend(fontsize=9, loc="lower right")
    fig.suptitle(title)
    fig.tight_layout()
    plt.show()
