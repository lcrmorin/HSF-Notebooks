"""Data preparation and presentation for 12bcd_geography_and_climate_model_resolution."""

from IPython.display import display
import numpy as np
import pandas as pd


def analyze_ar_sheet(
    sheet,
    has_ocean,
    *,
    DATA_DIR,
    STATS_COLS,
    compute_horizontal_resolution_angle,
    compute_stats,
    resolution_to_angular,
):
    T = pd.read_excel(f"{DATA_DIR}/chap12_ipcc_grid.xlsx", sheet_name=sheet)
    _A_res = T["A_Resolution"].map(resolution_to_angular)
    T["A_angle_phi"] = _A_res.map(lambda r: r.delta_phi)
    T["A_angle_lambda"] = _A_res.map(lambda r: r.delta_lambda)

    def resolution_stats_block(delta_phi, delta_lambda):
        R_0, R_45, R_avg = compute_horizontal_resolution_angle(
            delta_phi.values, delta_lambda.values
        )
        R_typical = np.sqrt(R_0 * R_45)
        rows = {
            "R_0 (phi=0)": compute_stats(R_0),
            "R_45 (phi=45deg)": compute_stats(R_45),
            "R_avg": compute_stats(R_avg),
            "R_typical": compute_stats(R_typical),
        }
        return pd.DataFrame(rows, index=STATS_COLS).T

    print(f"=== {sheet}: atmosphere grid resolution (km) ===")
    display(resolution_stats_block(T["A_angle_phi"], T["A_angle_lambda"]).round(0))

    print(f"=== {sheet}: vertical-level counts ===")
    level_rows = {"A_Level (atmosphere)": compute_stats(T["A_Level"])}
    if has_ocean:
        level_rows["O_Level (ocean)"] = compute_stats(T["O_Level"])
    display(pd.DataFrame(level_rows, index=STATS_COLS).T.round(1))

    if has_ocean:
        _O_res = T["O_Resolution"].map(resolution_to_angular)
        T["O_angle_phi"] = _O_res.map(lambda r: r.delta_phi)
        T["O_angle_lambda"] = _O_res.map(lambda r: r.delta_lambda)
        print(f"=== {sheet}: ocean grid resolution (km) ===")
        display(resolution_stats_block(T["O_angle_phi"], T["O_angle_lambda"]).round(0))
    print()


def show_local_resolution(coarse, fine, asset):
    """Compare depth assigned to one asset at two spatial resolutions."""
    import matplotlib.pyplot as plt
    import numpy as np

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
    for ax, cells in zip(axes, (coarse, fine)):
        edges = np.linspace(0, 8, len(cells) + 1)
        mesh = ax.pcolormesh(
            edges, edges, cells, cmap="Blues", vmin=0, vmax=2,
            edgecolors="0.65", linewidth=0.5,
        )
        ax.scatter(*asset, marker="*", s=170, color="#ef8c31", edgecolor="black")
        step = 8 / len(cells)
        row, column = int(asset[1] // step), int(asset[0] // step)
        ax.set(
            aspect="equal", xlabel="East (km)", ylabel="North (km)",
            title=f"{step:g} km grid · asset cell {cells[row, column]:.2f} m",
        )
    fig.colorbar(mesh, ax=axes, label="Mean flood depth (m)")
    plt.show()
