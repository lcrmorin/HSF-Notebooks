"""Chart layouts for 16f_chap11_carbon_portfolio_optimization."""

import matplotlib.pyplot as plt


def plot_full_sweep_and_diagrams_27(*, color_blue, color_red, stat1, stat2):
    """Compare tracking error at the same percentage cut under both scope definitions."""
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(
        100 * stat1[:, 2],
        100 * stat1[:, 1],
        "-",
        color=color_blue,
        lw=1.5,
        label="Scopes 1 and 2",
    )
    ax.plot(
        100 * stat2[:, 2],
        100 * stat2[:, 1],
        "--",
        color=color_red,
        lw=1.5,
        label="Scopes 1 to 3",
    )
    ax.set_xlabel("WACI reduction (%)")
    ax.set_ylabel("Annual tracking error (%)")
    for stats, color in [(stat1, color_blue), (stat2, color_red)]:
        ax.scatter(100 * stats[[20, 50], 2], 100 * stats[[20, 50], 1], color=color, zorder=4)
    ax.set_xlim(0, 90)
    ax.set_ylim(bottom=0)
    ax.grid(True, alpha=0.3)
    ax.legend()
    plt.tight_layout()
    plt.show()


def plot_full_sweep_and_diagrams_28(
    *, color_blue, color_red, stat1, stat2, x1_path, x2_path
):
    """Show the issuer weights behind each point on the two frontiers."""
    fig, axes = plt.subplots(2, 4, figsize=(12, 6), sharex=True)
    for i, ax in enumerate(axes.flat):
        ax.plot(
            100 * stat1[:, 2],
            100 * x1_path[i, :],
            "-",
            color=color_blue,
            lw=1.5,
            label="Scopes 1 and 2",
        )
        ax.plot(
            100 * stat2[:, 2],
            100 * x2_path[i, :],
            "--",
            color=color_red,
            lw=1.5,
            label="Scopes 1 to 3",
        )
        ax.set_title(f"Issuer {i + 1}", fontsize=10)
        ax.set_xticks([0, 20, 50, 70, 90])
        ax.set_xlim(0, 90)
        ax.grid(True, alpha=0.3)
    fig.supxlabel("WACI reduction (%)")
    fig.supylabel("Portfolio weight (%)")
    axes.flat[0].legend(fontsize=9)
    plt.tight_layout()
    plt.show()
