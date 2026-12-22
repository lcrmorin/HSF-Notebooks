"""Data preparation and presentation for 10cde_externalities_and_environmental_policy."""

from IPython.display import display
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

color_black = "#000000"
color_blue = "#1f77b4"
color_green = "#2ca02c"
color_red = "#d62728"
color_violet = "#9467bd"


def dwl_shift_diagram(
    shift,
    params1,
    params2,
    point_offsets,
    point_labels,
    curve_labels,
    legend_loc,
    use_latex_points=False,
    *,
    intersect,
    smb,
    smc,
):
    """Shared construction for the five comparative-statics diagrams below.

    shift: 'cost' (SMC shifts, SMB fixed) or 'benefit' (SMB shifts, SMC fixed).
    params1: (alpha_B, beta_B, alpha_C1, beta_C1) — the fixed curve plus the
      *original* version of the shifting curve.
    params2: (alpha_C2, beta_C2) if shift == 'cost', or (alpha_B2, beta_B2)
      if shift == 'benefit' — the *shifted* version of the shifting curve.
    """
    q = np.arange(0, 22.01, 0.5)
    alpha_B, beta_B, alpha_C1, beta_C1 = params1

    if shift == "cost":
        alpha_C2, beta_C2 = params2
        curve_fixed_y = smb(q, alpha_B, beta_B)
        curve_v1_y = smc(q, alpha_C1, beta_C1)
        curve_v2_y = smc(q, alpha_C2, beta_C2)
        qA, pA = intersect(alpha_B, beta_B, alpha_C1, beta_C1)
        qB, pB = intersect(alpha_B, beta_B, alpha_C2, beta_C2)
        pE = pA
        qE = (pE - alpha_C2) / beta_C2
        qD, pD = qE, smb(qE, alpha_B, beta_B)
        qC, pC = qA, smc(qA, alpha_C2, beta_C2)
    else:
        alpha_B2, beta_B2 = params2
        curve_fixed_y = smc(q, alpha_C1, beta_C1)
        curve_v1_y = smb(q, alpha_B, beta_B)
        curve_v2_y = smb(q, alpha_B2, beta_B2)
        qA, pA = intersect(alpha_B, beta_B, alpha_C1, beta_C1)
        qB, pB = intersect(alpha_B2, beta_B2, alpha_C1, beta_C1)
        pE = pA
        qE = (alpha_B2 - pE) / beta_B2
        qD, pD = qE, smc(qE, alpha_C1, beta_C1)
        qC, pC = qA, smb(qA, alpha_B2, beta_B2)

    fig, ax = plt.subplots(figsize=(8, 8))
    # Color convention: blue is always the SMB-side curve at its original
    # level (the fixed SMB when SMC is shifting, or SMB1 when SMB itself is
    # shifting), green is always the SMC-side curve at its original level,
    # and red is always the shifted (v2) curve, whichever side it's on.
    if shift == "cost":
        blue_y, green_y = curve_fixed_y, curve_v1_y
    else:
        blue_y, green_y = curve_v1_y, curve_fixed_y
    ax.plot(q, blue_y, color=color_blue, lw=1.5)
    ax.plot(q, green_y, color=color_green, lw=1.5)
    ax.plot(q, curve_v2_y, color=color_red, lw=1.5)

    # dotted guide lines to A and B
    ax.plot([0, qA], [pA, pA], ":", color=color_black, lw=1.5)
    ax.plot([qA, qA], [0, pA], ":", color=color_black, lw=1.5)
    ax.plot([0, qB], [pB, pB], ":", color=color_black, lw=1.5)
    ax.plot([qB, qB], [0, pB], ":", color=color_black, lw=1.5)
    # vertical guide at the shared E/D quantity, and at C's quantity
    ax.plot([qE, qE], [0, max(pE, pD)], ":", color=color_black, lw=1.5)
    ax.plot([qC, qC], [0, pC], ":", color=color_black, lw=1.5)

    pts = [(qA, pA), (qB, pB), (qE, pE), (qD, pD), (qC, pC)]
    ax.scatter(
        [p[0] for p in pts], [p[1] for p in pts], s=25, color=color_black, zorder=5
    )
    labels = (
        ["$A$", "$B$", "$E$", "$D$", "$C$"]
        if use_latex_points
        else ["A", "B", "E", "D", "C"]
    )
    for (px, py), lab, (dx, dy) in zip(pts, labels, point_offsets):
        ax.text(px + dx, py + dy, lab, fontsize=10, ha="center", va="center")

    for text, x, y, color, ha in curve_labels:
        ax.text(x, y, text, color=color, fontsize=10, ha=ha)

    patch1 = ax.fill(
        [qA, qB, qC], [pA, pB, pC], color=color_red, alpha=0.30, edgecolor="none"
    )[0]
    patch2 = ax.fill(
        [qB, qE, qD], [pB, pE, pD], color=color_violet, alpha=0.30, edgecolor="none"
    )[0]

    ax.set_xlim(0, 22)
    ax.set_ylim(0, 22)
    ax.set_xticks(np.arange(0, 23, 2))
    ax.set_yticks(np.arange(0, 23, 2))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_xlabel("$q$", fontsize=12)
    ax.set_ylabel("$p$", fontsize=12)
    ax.legend(
        [patch1, patch2],
        [r"$\mathrm{DWL}(q_1^{\star})$", r"$\mathrm{DWL}(p_2^{\star})$"],
        fontsize=12,
        loc=legend_loc,
    )
    plt.tight_layout()
    plt.show()


def display_weitzman_example(
    alpha_B,
    beta_B,
    alpha_C,
    beta_C,
    epsilon_i,
    p_i,
    check_numerical=False,
    *,
    quad,
    weitzman_example,
):
    result = weitzman_example(alpha_B, beta_B, alpha_C, beta_C, epsilon_i, p_i)
    epsilon_i = result.epsilon_i
    p_i = result.p_i

    def dW(q, epsilon):
        return (alpha_B - beta_B * q) - (alpha_C + beta_C * q + epsilon)

    def W_analytical(q, epsilon):
        return ((alpha_B - alpha_C - epsilon) - 0.5 * q * (beta_B + beta_C)) * q

    if check_numerical:
        W_numerical = np.array(
            [
                [quad(dW, 0, qv, args=(eps,))[0] for qv in [0, 1, 2, 3, 4]]
                for eps in epsilon_i
            ]
        )
        W_check = np.array(
            [[W_analytical(qv, eps) for qv in [0, 1, 2, 3, 4]] for eps in epsilon_i]
        )
        max_err = np.max(np.abs(W_numerical - W_check))
        print(
            f"Max |analytical - numerical (scipy.integrate.quad)| welfare error: {max_err:.2e}"
        )

    table = pd.DataFrame(
        {
            "epsilon_i": epsilon_i,
            "p_i": p_i,
            "q*_i (ex-post optimum)": result.q_star_i,
            "q1*_i (quantity instr.)": result.q1_ast_i,
            "q2*_i (price instr.)": result.q2_ast_i,
            "W(q1*_i)": result.w_q1_ast_i,
            "W(q2*_i)": result.w_q2_ast_i,
        }
    )
    display(table.round(3))
    print(
        f"mean(epsilon) = {result.mean_epsilon:.3f}, sigma(epsilon) = {result.sigma_epsilon:.3f}"
    )
    print(f"q* = {result.q_ast:.3f}, p* = {result.p_ast:.3f}")
    print(f"E[W(q1*)] (quantity instrument) = {result.e_w_q1_ast:.4f}")
    print(f"E[W(q2*)] (price instrument)    = {result.e_w_q2_ast:.4f}")
    print(
        f"Delta(W) = E[W(q2*)] - E[W(q1*)] = {result.delta_w:.4f}  "
        f"(closed form: {result.delta_w_analytical:.4f})"
    )
    winner = "price" if result.delta_w > 0 else "quantity"
    print(
        f"-> beta_C={beta_C} {'>' if beta_C > beta_B else '<'} beta_B={beta_B}, "
        f"so the {winner} instrument dominates in expectation."
    )
    return result
