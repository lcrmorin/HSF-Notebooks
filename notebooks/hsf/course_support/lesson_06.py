"""Data preparation and presentation for 06_engagement."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def load_resolutions(year, *, DATA_DIR):
    df = pd.read_excel(
        f"{DATA_DIR}/chap6_voting_ShareAction_{year}.xlsx",
        sheet_name="Resolutions",
        header=0,
    )
    df.columns = ["voting", "topic", "sponsor"]
    return df


def load_panel(years_label, *, DATA_DIR):
    df = pd.read_excel(
        f"{DATA_DIR}/chap6_voting_ShareAction_{years_label}.xlsx",
        sheet_name="Feuil1",
        header=[0, 1],
    )
    return df


def say_resolution_chart(year, topic_label, colours, *, color_black, resolutions):
    df = resolutions[year]
    sub = (
        df.loc[df["topic"] == topic_label].sort_values("voting").reset_index(drop=True)
    )
    mgmt = sub["sponsor"] == "Management"
    s = np.arange(1, len(sub) + 1)

    stats = pd.DataFrame(
        {
            "n": [(~mgmt).sum(), mgmt.sum()],
            "mean": [sub.loc[~mgmt, "voting"].mean(), sub.loc[mgmt, "voting"].mean()],
            "min": [sub.loc[~mgmt, "voting"].min(), sub.loc[mgmt, "voting"].min()],
            "max": [sub.loc[~mgmt, "voting"].max(), sub.loc[mgmt, "voting"].max()],
        },
        index=["Shareholder", "Management"],
    )
    print(f"--- {year} {topic_label} ---")
    print(stats.round(2).to_string())

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(s[~mgmt], sub.loc[~mgmt, "voting"], color=colours[0], label="Shareholder")
    ax.bar(s[mgmt], sub.loc[mgmt, "voting"], color=colours[1], label="Management")
    ax.axhline(50, color=color_black, linewidth=1.5)
    ax.axvline(6.5, color=color_black, linewidth=1.0, linestyle="--")
    ax.set_ylim(0, 100)
    ax.set_yticks(np.arange(0, 101, 10))
    ax.grid(True, axis="y", alpha=0.5)
    ax.legend(loc="lower right")
    ax.spines[["top", "right"]].set_visible(False)
    fig.patch.set_facecolor("white")
    plt.tight_layout()
    plt.show()
