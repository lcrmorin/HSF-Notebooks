"""Data preparation and presentation for 15a_copula_functions_and_diagrams."""

import numpy as np
import matplotlib.pyplot as plt


def four_panel_copula_density(
    pdf_fn,
    theta,
    title,
    *,
    invgamma,
    norm,
    seqa,
    t_dist,
    u1_46,
    u2_46,
    x1_46,
    x2_46,
    x3_46
):
    """Plot four panels for a bivariate copula density pdf_fn(u1, u2, theta).

    The density must broadcast element-wise. Callers adapt the Gaussian
    copula's paired-column interface where needed.

    The u2_46 grid includes 1.0, where the Gaussian quantile is infinite.
    The resulting NaN boundary cell is suppressed in the plot.
    """
    with np.errstate(invalid="ignore", divide="ignore"):
        U1u, U2u = np.meshgrid(u1_46, u2_46, indexing="ij")
        pdf1 = pdf_fn(U1u, U2u, theta)

        X1, X2 = np.meshgrid(x1_46, x2_46, indexing="ij")
        pdf2 = pdf_fn(norm.cdf(X1), norm.cdf(X2), theta) * norm.pdf(X1) * norm.pdf(X2)
        pdf3 = (
            pdf_fn(norm.cdf(X1), t_dist.cdf(X2, 2), theta)
            * norm.pdf(X1)
            * t_dist.pdf(X2, 2)
        )

        X3, X2b = np.meshgrid(x3_46, x2_46, indexing="ij")
        pdf4 = (
            pdf_fn(invgamma.cdf(X3, 2, scale=1.5), t_dist.cdf(X2b, 5), theta)
            * invgamma.pdf(X3, 2, scale=1.5)
            * t_dist.pdf(X2b, 5)
        )

    panels = [
        (
            U1u,
            U2u,
            pdf1,
            [0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75],
            (0, 1),
            (0, 1),
            np.arange(0, 1.01, 0.2),
            np.arange(0, 1.01, 0.2),
            r"$\mathcal{U}_{[0,1]}$",
            r"$\mathcal{U}_{[0,1]}$",
        ),
        (
            X1,
            X2,
            pdf2,
            [0.001, 0.005] + list(seqa(0.01, 0.02, 10)),
            (-4, 4),
            (-4, 4),
            np.arange(-4, 4.1, 2),
            np.arange(-4, 4.1, 2),
            r"$\mathcal{N}(0,1)$",
            r"$\mathcal{N}(0,1)$",
        ),
        (
            X1,
            X2,
            pdf3,
            None,
            (-4, 4),
            (-4, 4),
            np.arange(-4, 4.1, 2),
            np.arange(-4, 4.1, 2),
            r"$\mathcal{N}(0,1)$",
            r"$t_2$",
        ),
        (
            X3,
            X2b,
            pdf4,
            None,
            (0, 6),
            (-4, 4),
            np.arange(0, 6.1, 2),
            np.arange(-4, 4.1, 2),
            r"$\mathcal{IG}(2,1.5)$",
            r"$t_5$",
        ),
    ]

    fig, axes = plt.subplots(2, 2, figsize=(9, 8))
    for ax, (X, Y, Z, levels, xlim, ylim, xt, yt, xlab, ylab) in zip(axes.flat, panels):
        if levels is None:
            ax.contour(X, Y, Z)
        else:
            ax.contour(X, Y, Z, levels=levels)
        ax.set_xlabel(xlab)
        ax.set_ylabel(ylab)
        ax.set_xlim(xlim)
        ax.set_ylim(ylim)
        ax.set_xticks(xt)
        ax.set_yticks(yt)
    fig.suptitle(title)
    plt.tight_layout()
    plt.show()
    return pdf1, pdf2, pdf3, pdf4
