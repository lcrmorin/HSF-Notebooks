"""Data preparation and presentation for 04ab_esg_markets_and_labelled_bonds."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_issuance(data, names, years):
    """Show flows and cumulative issuance in billions of dollars."""
    issuance = data
    cumulative = np.cumsum(data, axis=0)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    for ax, d, title in [
        (axes[0], issuance, "Annual issuance ($bn)"),
        (axes[1], cumulative, "Cumulative issuance ($bn)"),
    ]:
        bottom = np.zeros(len(years))
        for j, name in enumerate(names):
            ax.bar(years, d[:, j], bottom=bottom, label=name)
            bottom += d[:, j]
        ax.set_title(title)
        ax.grid(axis="y")
    axes[1].legend(fontsize=8, loc="upper left")
    plt.tight_layout()
    plt.show()

    return issuance_shares(data, names, years)


def issuance_shares(data, names, years):
    """Return each category's share of the total issued over the supplied years."""
    if len(data) != len(years):
        raise ValueError("Provide one row per year")
    amount = data.sum(axis=0)
    freq = 100 * amount / amount.sum()
    return pd.DataFrame(
        {
            "Category": names,
            "Issued ($bn)": amount.round(0),
            "Share (%)": freq.round(1),
        }
    ).sort_values("Issued ($bn)", ascending=False)


def load_cbi_sheet(xlsx_name, sheet, *, DATA_DIR):
    df = pd.read_excel(f"{DATA_DIR}/{xlsx_name}", sheet_name=sheet, header=None)
    years = df.iloc[0, 1:].dropna().astype(int).values
    names = df.iloc[1:, 0].dropna().tolist()
    data = (
        df.iloc[1 : 1 + len(names), 1 : 1 + len(years)].fillna(0).values.astype(float)
    )
    return years, names, data.T
