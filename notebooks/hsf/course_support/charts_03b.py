"""Chart layouts for 03b_pastor_pedersen_te."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_3_2_the_maximum_information_ratio_portfolio_36(
    *, IR_max, ar_arr, target, te_arr, x_line, y_line
):
    "Draw 3.2 The maximum-information-ratio portfolio."
    fig, ax = plt.subplots(figsize=(7.5, 5.5))
    ax.plot(
        1e4 * te_arr, 1e4 * ar_arr, "-", color="tab:blue", lw=1.5, label="TE frontier"
    )
    ax.plot(
        1e4 * x_line,
        1e4 * y_line,
        "--",
        color="tab:red",
        lw=1.5,
        label="Active market line",
    )
    ax.plot(
        [1e4 * target.tracking_error] * 2,
        [0, 1e4 * target.active_return],
        "--",
        color="black",
        lw=1.75,
    )
    ax.plot(
        1e4 * target.tracking_error,
        1e4 * target.active_return,
        "+",
        color="tab:red",
        markersize=13,
        mew=2.5,
        label=r"$w^\ast$ (300bps TE target)",
    )
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlabel(r"$\sigma(w \mid b)$ (in bps)")
    ax.set_ylabel(r"$\mu(w \mid b)$ (in bps)")
    ax.set_xlim(0, 410)
    ax.set_ylim(-15, 55)
    ax.grid(True)
    ax.legend(fontsize=10, loc="lower right")
    plt.show()

    print(f"Max information ratio: {IR_max:.4f}")
    print(
        f"300bps-TE-target portfolio: active return={1e4 * target.active_return:.1f}bps, gamma={target.gamma:.4f}"
    )
