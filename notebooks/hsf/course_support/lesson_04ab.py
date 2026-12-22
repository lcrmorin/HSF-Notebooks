"""Data preparation and presentation for 04ab_esg_markets_and_labelled_bonds."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def stacked_issuance_outstanding(
    data, names, years, title_suffix="", ylim_outstanding=None
):
    issuance = data
    outstanding = np.cumsum(data, axis=0)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    for ax, d, title in [
        (axes[0], issuance, f"Issuance ($bn){title_suffix}"),
        (axes[1], outstanding, f"Outstanding ($bn){title_suffix}"),
    ]:
        bottom = np.zeros(len(years))
        for j, name in enumerate(names):
            ax.bar(years, d[:, j], bottom=bottom, label=name)
            bottom += d[:, j]
        ax.set_title(title)
        ax.grid(axis="y")
    if ylim_outstanding is not None:
        axes[1].set_ylim(*ylim_outstanding)
    axes[1].legend(fontsize=8, loc="upper left")
    plt.tight_layout()
    plt.show()

    amount = outstanding[-1]
    freq = 100 * amount / amount.sum()
    return pd.DataFrame(
        {
            "Category": names,
            "Outstanding ($bn)": amount.round(0),
            "Share (%)": freq.round(1),
        }
    ).sort_values("Outstanding ($bn)", ascending=False)


def load_cbi_sheet(xlsx_name, sheet, *, DATA_DIR):
    df = pd.read_excel(f"{DATA_DIR}/{xlsx_name}", sheet_name=sheet, header=None)
    years = df.iloc[0, 1:].dropna().astype(int).values
    names = df.iloc[1:, 0].dropna().tolist()
    data = (
        df.iloc[1 : 1 + len(names), 1 : 1 + len(years)].fillna(0).values.astype(float)
    )
    return years, names, data.T
