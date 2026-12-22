"""Data preparation and presentation for 13ef_rating_transitions_and_climate_stress."""

import matplotlib.pyplot as plt


def panel_plot(t, curves, ylabel, ylim_max, xlim=150, ytick3=None, *, RATINGS, colors):
    """Shared 2x2 panel layout: (AAA,AA), (A,BBB), (BB,B), (CCC alone)."""
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    pairs = [(0, 1), (2, 3), (4, 5), (6, None)]
    for iter_i, (ax, (c1, c2)) in enumerate(zip(axes.flat, pairs)):
        ax.plot(
            t, curves[:, c1], "-", color=colors[c1], linewidth=1.5, label=RATINGS[c1]
        )
        if c2 is not None:
            ax.plot(
                t,
                curves[:, c2],
                "--",
                color=colors[c2],
                linewidth=1.5,
                label=RATINGS[c2],
            )
        ax.grid(True, alpha=0.5)
        ax.set_xlabel("$t$", fontsize=11)
        ax.set_ylabel(ylabel, fontsize=11)
        ax.legend(fontsize=10, loc="upper left")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.set_xlim(0, xlim)
        ax.set_ylim(0, ylim_max[iter_i])
        if iter_i == 2 and ytick3 is not None:
            ax.set_yticks(ytick3)
    plt.tight_layout()
    plt.show()


def panel_plot_2x2(
    t, curves, ylabel, xlim=150, ylim_max=None, ytick_idx2=None, *, RATINGS, colors
):
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    pairs = [(0, 1), (2, 3), (4, 5), (6, None)]
    for i, (ax, (c1, c2)) in enumerate(zip(axes.flat, pairs)):
        ax.plot(
            t, curves[:, c1], "-", color=colors[c1], linewidth=1.5, label=RATINGS[c1]
        )
        if c2 is not None:
            ax.plot(
                t,
                curves[:, c2],
                "--",
                color=colors[c2],
                linewidth=1.5,
                label=RATINGS[c2],
            )
        ax.grid(True, alpha=0.5)
        ax.set_xlabel("$t$", fontsize=11)
        ax.set_ylabel(ylabel, fontsize=11)
        ax.legend(fontsize=10, loc="upper left" if ylabel != "$S(t)$" else "lower left")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.set_xlim(0, xlim)
        if ylim_max is not None:
            ax.set_ylim(0, ylim_max[i])
    plt.tight_layout()
    plt.show()
