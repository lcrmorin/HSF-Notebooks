"""Data preparation and presentation for 16e_chap10_transition_risk_welfare."""

import matplotlib.pyplot as plt

color_blue = "#1f77b4"
color_green = "#2ca02c"
color_red = "#d62728"
color_violet = "#ff33ff"


def plot_welfare_diagram(r, title):
    fig, ax = plt.subplots(figsize=(7, 7))
    x1 = r["x1_grid"]

    ax.plot(
        x1, r["x2_utility_t0"], "-", color=color_blue, linewidth=1.5, label=r"$u_0$"
    )
    ax.plot(x1, r["x2_budget_t0"], "--", color=color_blue, linewidth=1.5)
    ax.plot(x1, r["x2_utility_t1"], "-", color=color_red, linewidth=1.5, label=r"$u_1$")
    ax.plot(x1, r["x2_budget_t1"], "--", color=color_red, linewidth=1.5)
    ax.plot(x1, r["x2_budget_cv"], "--", color=color_green, linewidth=1.5)
    ax.plot(x1, r["x2_budget_ev"], "--", color=color_violet, linewidth=1.5)

    ax.plot(
        [0, r["x1_star_t0"]],
        [r["x2_star_t0"]] * 2,
        ":",
        color=color_blue,
        linewidth=2.0,
    )
    ax.plot(
        [r["x1_star_t0"]] * 2,
        [0, r["x2_star_t0"]],
        ":",
        color=color_blue,
        linewidth=2.0,
    )
    ax.plot(
        [0, r["x1_star_t1"]], [r["x2_star_t1"]] * 2, ":", color=color_red, linewidth=2.0
    )
    ax.plot(
        [r["x1_star_t1"]] * 2, [0, r["x2_star_t1"]], ":", color=color_red, linewidth=2.0
    )
    ax.plot(
        [0, r["x1_star_cv"]],
        [r["x2_star_cv"]] * 2,
        ":",
        color=color_green,
        linewidth=2.0,
    )
    ax.plot(
        [r["x1_star_cv"]] * 2,
        [0, r["x2_star_cv"]],
        ":",
        color=color_green,
        linewidth=2.0,
    )
    ax.plot(
        [0, r["x1_star_ev"]],
        [r["x2_star_ev"]] * 2,
        ":",
        color=color_violet,
        linewidth=2.0,
    )
    ax.plot(
        [r["x1_star_ev"]] * 2,
        [0, r["x2_star_ev"]],
        ":",
        color=color_violet,
        linewidth=2.0,
    )

    ax.plot([0, 0], [r["y_cv"], r["y_t0"]], "-", color=color_green, linewidth=4.0)
    ax.text(
        -0.25,
        0.5 * (r["y_cv"] + r["y_t0"]),
        "CV",
        fontsize=12,
        va="center",
        color=color_green,
        fontweight="bold",
    )
    ax.plot([0, 0], [r["y_ev"], r["y_t0"]], "-", color=color_violet, linewidth=4.0)
    ax.text(
        -0.25,
        0.5 * (r["y_ev"] + r["y_t0"]),
        "EV",
        fontsize=12,
        va="center",
        color=color_violet,
        fontweight="bold",
    )

    ax.scatter(
        [r["x1_star_t0"]],
        [r["x2_star_t0"]],
        s=50,
        color=color_blue,
        zorder=5,
        label="A",
    )
    ax.scatter(
        [r["x1_star_t1"]], [r["x2_star_t1"]], s=50, color=color_red, zorder=5, label="B"
    )
    ax.scatter(
        [r["x1_star_cv"]],
        [r["x2_star_cv"]],
        s=50,
        color=color_green,
        zorder=5,
        label="C",
    )
    ax.scatter(
        [r["x1_star_ev"]],
        [r["x2_star_ev"]],
        s=50,
        color=color_violet,
        zorder=5,
        label="D",
    )

    ax.set_xlabel(r"$x_1$")
    ax.set_ylabel(r"$x_2$")
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 4)
    ax.set_title(title)
    ax.legend(loc="upper right", fontsize=10)
    plt.tight_layout()
    plt.show()
