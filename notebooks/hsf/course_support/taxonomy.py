"""Draw the supplied GICS hierarchy and satellite membership."""

import numpy as np
import matplotlib.pyplot as plt


def plot_taxonomy(gics_code, satellite):
    def stable_unique(a):
        seen, out = set(), []
        for v in a:
            if v not in seen:
                seen.add(v)
                out.append(v)
        return np.array(out)

    gics_code1 = stable_unique(gics_code[:, 0])
    gics_code2 = stable_unique(gics_code[:, 1])
    gics_code3 = stable_unique(gics_code[:, 2])
    gics_code4 = stable_unique(gics_code[:, 3])
    n1, n2, n3 = len(gics_code1), len(gics_code2), len(gics_code3)

    def child_counts(child_codes, parent_codes, divisor):
        return np.array([np.sum(child_codes // divisor == p) for p in parent_codes])

    gics_n1 = child_counts(gics_code2, gics_code1, 100)  # industry groups per sector
    gics_n2 = child_counts(gics_code3, gics_code2, 100)  # industries per industry group
    gics_n3 = child_counts(gics_code4, gics_code3, 100)  # sub-industries per industry

    h = 110.0

    def subdivide(y_boundaries, counts):
        out = []
        for j, z in enumerate(counts):
            y0, dy = y_boundaries[j], y_boundaries[j] - y_boundaries[j + 1]
            for i in range(int(z)):
                out.append(y0 - i * (dy / z))
        out.append(0.0)
        return np.array(out)

    all_y1 = np.array([h * (n1 - j) / n1 for j in range(n1 + 1)])
    all_y2 = subdivide(all_y1, gics_n1)
    all_y3 = subdivide(all_y2, gics_n2)
    all_y4 = subdivide(all_y3, gics_n3)

    fig, ax = plt.subplots(figsize=(9, 7))

    def hline(x0, x1, y):
        ax.plot([x0, x1], [y, y], "-", color="black", lw=0.7)

    def vline(x, y0, y1):
        ax.plot([x, x], [y0, y1], "-", color="black", lw=0.7)

    vline(1, 0, h)
    for j in range(n1):
        hline(1, 2, all_y1[j])
        ax.text(
            1.5,
            h * (n1 - j - 0.5) / n1,
            str(gics_code1[j]),
            ha="center",
            va="center",
            color="tab:blue",
            fontsize=9,
            fontweight="bold",
        )
    hline(1, 2, 0)
    vline(2, 0, h)

    for j in range(n1):
        z, y0, dy = gics_n1[j], all_y1[j], all_y1[j] - all_y1[j + 1]
        for i in range(int(z)):
            hline(2, 3, y0 - i * (dy / z))
    hline(2, 3, 0)
    vline(3, 0, h)

    for j in range(n2):
        z, y0, dy = gics_n2[j], all_y2[j], all_y2[j] - all_y2[j + 1]
        for i in range(int(z)):
            hline(3, 4, y0 - i * (dy / z))
    hline(3, 4, 0)
    vline(4, 0, h)

    for j in range(n3):
        z, y0, dy = gics_n3[j], all_y3[j], all_y3[j] - all_y3[j + 1]
        for i in range(int(z)):
            hline(4, 5, y0 - i * (dy / z))
    hline(4, 5, 0)
    vline(5, 0, h)

    for j in range(n1):
        hline(5, 6, all_y1[j])
    hline(5, 6, 0)
    vline(6, 0, h)

    for j in range(len(satellite)):
        if satellite[j]:
            y1_, y2_ = all_y4[j], all_y4[j + 1]
            ax.fill(
                [5, 6, 6, 5],
                [y1_, y1_, y2_, y2_],
                color="tab:green",
                edgecolor="tab:green",
            )

    for x, label in zip(
        [1.5, 2.5, 3.5, 4.5], ["Sector", "Industry\nGroup", "Industry", "Sub-industry"]
    ):
        ax.text(
            x,
            115,
            label,
            ha="center",
            va="center",
            color="tab:red",
            fontsize=10,
            fontweight="bold",
        )
    ax.text(
        5.5,
        115,
        "Satellite",
        ha="center",
        va="center",
        color="tab:green",
        fontsize=10,
        fontweight="bold",
    )

    ax.set_xlim(0.95, 6.05)
    ax.set_ylim(-1, 121)
    ax.axis("off")
    plt.show()
