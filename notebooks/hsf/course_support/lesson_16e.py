"""Budget lines and utility curves for Exercise 10.1."""

import matplotlib.pyplot as plt


def plot_welfare_diagram(r, title):
    """Show the two transfers using the same quantity scales."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.7), sharey=True, layout="constrained")
    fig.suptitle(title)
    for ax, measure, reference, prices, color, heading in [
        (axes[0], "cv", "t0", "t1", "#007569", "Restore original utility at new prices"),
        (axes[1], "ev", "t1", "t0", "#704b94", "Reach new utility at original prices"),
    ]:
        x = r["x1_grid"]
        ax.plot(x, r[f"x2_utility_{reference}"], color="#2466a0", label="Target utility")
        ax.plot(x, r[f"x2_budget_{prices}"], ls="--", color="0.5", label="Budget before transfer")
        ax.plot(x, r[f"x2_budget_{measure}"], ls="--", color=color, label="Budget after transfer")
        ax.scatter(r[f"x1_star_{measure}"], r[f"x2_star_{measure}"], color=color, zorder=4)
        ax.set(xlim=(0, 4), ylim=(0, 4.15), xlabel="Units of good 1", title=heading)
        ax.text(0.96, 0.9, f"{measure.upper()} = {r[measure]:+.3f}",
                ha="right", color=color, weight="bold", transform=ax.transAxes)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("Units of good 2")
    axes[1].legend(frameon=False, loc="upper right", bbox_to_anchor=(1, 0.85), fontsize=9)
    plt.show()
