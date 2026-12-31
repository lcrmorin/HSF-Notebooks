"""Plot measured values in census quadrat order."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap


def plot_quadrat_grid(values, title, *, grid_shape):
    grid = np.asarray(values).reshape(grid_shape)
    fig, ax = plt.subplots(figsize=(10, 5), layout="constrained")
    colors = LinearSegmentedColormap.from_list("forest", ["#f2f7e9", "#79c1ac", "#005453"])
    image = ax.imshow(grid, cmap=colors)
    for (row, column), value in np.ndenumerate(grid):
        color = "white" if image.norm(value) > .67 else "#102f3a"
        ax.text(column, row, f"{value:.0f}", ha="center", va="center", color=color)
        if value in (grid.min(), grid.max()):
            ax.add_patch(plt.Circle((column, row), .44, fill=False, color=color, lw=2))
    ax.set_xticks(range(grid_shape[1]), np.arange(1, grid_shape[1]+1))
    ax.set_yticks(range(grid_shape[0]), np.arange(1, grid_shape[0]+1))
    ax.set(xlabel="Quadrat column", ylabel="Quadrat row", title=title)
    fig.colorbar(image, ax=ax, shrink=.82, label="Count per hectare")
    plt.show()
