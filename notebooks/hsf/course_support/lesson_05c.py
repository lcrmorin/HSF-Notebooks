"""Data preparation and presentation for 05c_biodiversity_abundance_models."""

import numpy as np
import matplotlib.pyplot as plt


def plot_quadrat_grid(values, title, *, grid_shape, mpatches):
    grid = values.reshape(grid_shape)
    vmin, vmax = grid.min(), grid.max()
    fig, ax = plt.subplots(figsize=(11, 6))
    rng = np.random.default_rng(1)
    colors = rng.random((grid.size, 3))
    for yi in range(grid_shape[0]):
        for xi in range(grid_shape[1]):
            idx = yi * grid_shape[1] + xi
            v = grid[yi, xi]
            ax.add_patch(
                mpatches.Rectangle((xi, yi), 1, 1, color=colors[idx], alpha=0.5)
            )
            ax.text(
                xi + 0.5, yi + 0.5, f"{v:.0f}", ha="center", va="center", fontsize=9
            )
            if v in (vmin, vmax):
                ax.add_patch(
                    mpatches.Circle(
                        (xi + 0.5, yi + 0.5),
                        0.4,
                        fill=False,
                        edgecolor="red",
                        linewidth=2,
                    )
                )
    ax.set_xlim(0, grid_shape[1])
    ax.set_ylim(0, grid_shape[0])
    ax.set_xlabel("$x$ (in 100m units)")
    ax.set_ylabel("$y$ (in 100m units)")
    ax.set_aspect("equal")
    ax.invert_yaxis()
    ax.set_title(title)
    plt.tight_layout()
