"""Data preparation and presentation for 09fg_transition_pathways_and_commitment_tracking."""

import numpy as np


def tale_chart(ax, raw, ylim, yticks, *, PchipInterpolator):
    raw = np.asarray(raw, dtype=float)
    data = raw.T
    data = data / data[0, :]
    nobs = data.shape[0]
    year = np.arange(2013, 2013 + nobs)

    track_record = data[:, 0].copy()
    track_record[year > 2020] = np.nan

    trend_base = data[:, 0].copy()
    trend_base[year < 2020] = np.nan

    targets = data[:, 3].copy()
    nze = data[:, 4].copy()

    series = {
        "Track record": track_record,
        "2020 trend": trend_base,
        "Targets": targets,
        "NZE scenario": nze,
    }
    colours = {
        "Track record": "tab:blue",
        "2020 trend": "tab:red",
        "Targets": "tab:purple",
        "NZE scenario": "tab:green",
    }
    styles = {
        "Track record": "-",
        "2020 trend": "-",
        "Targets": "--",
        "NZE scenario": "-.",
    }
    markers = {
        "Track record": "o",
        "2020 trend": "o",
        "Targets": "d",
        "NZE scenario": "p",
    }

    ax.axvline(2020, linestyle="--", color="black", linewidth=1.5)

    for name, y in series.items():
        mask = ~np.isnan(y)
        x, yv = year[mask], y[mask]
        if name == "2020 trend":
            # straight-line extrapolation from the 2020 value using the
            # slope implied by the next two points
            beta1 = yv[2] - yv[1]
            x_line = np.arange(2020, 2031)
            y_line = yv[0] + beta1 * (x_line - 2020)
            ax.plot(x_line, y_line, styles[name], color=colours[name], linewidth=1.5)
            ax.plot(
                x[1:],
                yv[1:],
                markers[name],
                color=colours[name],
                markersize=5,
                linestyle="none",
                label=name,
            )
        else:
            x_fine = np.linspace(x[0], x[-1], 400)
            y_fine = PchipInterpolator(x, yv)(x_fine)
            ax.plot(x_fine, y_fine, styles[name], color=colours[name], linewidth=1.5)
            ax.plot(
                x,
                yv,
                markers[name],
                color=colours[name],
                markersize=5,
                linestyle="none",
                label=name,
            )

    ax.set_xlim(2012, 2030)
    ax.set_xticks(range(2012, 2031, 2))
    ax.set_ylim(*ylim)
    ax.set_yticks(yticks)
    ax.spines[["top", "right"]].set_visible(False)
