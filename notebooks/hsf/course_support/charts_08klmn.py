"""Chart layouts for 08klmn_climate_scenarios_and_transition_risk."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_land_use_family_46(
    *,
    PchipInterpolator,
    SSP_COLORS,
    SSP_LABELS,
    SSP_STYLES,
    SSP_WIDTHS,
    d_ssp,
    get_sheet_order,
    plot_ssp_panel
):
    "Draw Land-use family."
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    plot_ssp_panel(
        axes[0, 0],
        "Urban",
        1,
        "Urban share (in \\%)",
        (50, 93),
        xlim=(2000, 2100),
        PchipInterpolator=PchipInterpolator,
        SSP_COLORS=SSP_COLORS,
        SSP_LABELS=SSP_LABELS,
        SSP_STYLES=SSP_STYLES,
        SSP_WIDTHS=SSP_WIDTHS,
        d_ssp=d_ssp,
        get_sheet_order=get_sheet_order,
    )
    plot_ssp_panel(
        axes[0, 1],
        "Forest",
        1000,
        "Forest (in bn ha)",
        (3.3, 4.30),
        xlim=(2000, 2100),
        scale_first_observation=True,
        PchipInterpolator=PchipInterpolator,
        SSP_COLORS=SSP_COLORS,
        SSP_LABELS=SSP_LABELS,
        SSP_STYLES=SSP_STYLES,
        SSP_WIDTHS=SSP_WIDTHS,
        d_ssp=d_ssp,
        get_sheet_order=get_sheet_order,
    )
    plot_ssp_panel(
        axes[1, 0],
        "Cropland",
        1000,
        "Cropland (in bn ha)",
        (1.40, 2.25),
        xlim=(2000, 2100),
        scale_first_observation=True,
        PchipInterpolator=PchipInterpolator,
        SSP_COLORS=SSP_COLORS,
        SSP_LABELS=SSP_LABELS,
        SSP_STYLES=SSP_STYLES,
        SSP_WIDTHS=SSP_WIDTHS,
        d_ssp=d_ssp,
        get_sheet_order=get_sheet_order,
    )
    plot_ssp_panel(
        axes[1, 1],
        "Pasture",
        1000,
        "Pasture (in bn ha)",
        (2.5, 3.7),
        xlim=(2000, 2100),
        scale_first_observation=True,
        legend=True,
        PchipInterpolator=PchipInterpolator,
        SSP_COLORS=SSP_COLORS,
        SSP_LABELS=SSP_LABELS,
        SSP_STYLES=SSP_STYLES,
        SSP_WIDTHS=SSP_WIDTHS,
        d_ssp=d_ssp,
        get_sheet_order=get_sheet_order,
    )
    plt.tight_layout()
    plt.show()


def plot_regional_population_growth_family_48(
    *,
    PchipInterpolator,
    SSP_COLORS,
    SSP_LABELS,
    SSP_STYLES,
    SSP_WIDTHS,
    d_ssp,
    get_sheet_order,
    plot_ssp_panel
):
    "Draw Regional population/growth family."
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    plot_ssp_panel(
        axes[0, 0],
        "Population_Africa",
        1000,
        "Africa Population (in bn)",
        (1, 5),
        xlim=(2000, 2100),
        scale_first_observation=True,
        PchipInterpolator=PchipInterpolator,
        SSP_COLORS=SSP_COLORS,
        SSP_LABELS=SSP_LABELS,
        SSP_STYLES=SSP_STYLES,
        SSP_WIDTHS=SSP_WIDTHS,
        d_ssp=d_ssp,
        get_sheet_order=get_sheet_order,
    )
    plot_ssp_panel(
        axes[0, 1],
        "Population_Asia",
        1000,
        "Asia Population (in bn)",
        (2.7, 6),
        xlim=(2000, 2100),
        scale_first_observation=True,
        PchipInterpolator=PchipInterpolator,
        SSP_COLORS=SSP_COLORS,
        SSP_LABELS=SSP_LABELS,
        SSP_STYLES=SSP_STYLES,
        SSP_WIDTHS=SSP_WIDTHS,
        d_ssp=d_ssp,
        get_sheet_order=get_sheet_order,
    )
    plot_ssp_panel(
        axes[1, 0],
        "Growth_Africa",
        1,
        "Africa GDP/Capita growth (in \\%)",
        (0.6, 5),
        xlim=(2000, 2100),
        scale_first_observation=True,
        PchipInterpolator=PchipInterpolator,
        SSP_COLORS=SSP_COLORS,
        SSP_LABELS=SSP_LABELS,
        SSP_STYLES=SSP_STYLES,
        SSP_WIDTHS=SSP_WIDTHS,
        d_ssp=d_ssp,
        get_sheet_order=get_sheet_order,
    )
    plot_ssp_panel(
        axes[1, 1],
        "Growth_Asia",
        1,
        "Asia GDP/Capita growth (in \\%)",
        (0, 8),
        xlim=(2000, 2100),
        scale_first_observation=True,
        legend=True,
        PchipInterpolator=PchipInterpolator,
        SSP_COLORS=SSP_COLORS,
        SSP_LABELS=SSP_LABELS,
        SSP_STYLES=SSP_STYLES,
        SSP_WIDTHS=SSP_WIDTHS,
        d_ssp=d_ssp,
        get_sheet_order=get_sheet_order,
    )
    plt.tight_layout()
    plt.show()
