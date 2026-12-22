"""Data preparation and presentation for 04c_the_greenium."""

import pandas as pd


def load_bond_sheet(xlsx_name, sheet, *, DATA_DIR):
    df = pd.read_excel(f"{DATA_DIR}/{xlsx_name}", sheet_name=sheet, header=None)
    dates = pd.to_datetime(df.iloc[2:, 2].values)
    cols = df.iloc[2:, [3, 4, 5, 6, 7, 8, 9, 10]].astype(float)
    cols.columns = [
        "OAS",
        "Spread_to_Worst",
        "YTM_sa",
        "YTM_conv",
        "YTW_conv",
        "YTW_sa",
        "Effective_Yield",
        "Excess_Return",
    ]
    cols.index = dates
    return cols


def load_greenium_series(xlsx_name, sheet, *, DATA_DIR):
    df = pd.read_excel(f"{DATA_DIR}/{xlsx_name}", sheet_name=sheet, header=0)
    df.columns = ["Date", "Mid_Yield", "Brown_Mid_Yield", "Greenium"]
    return df.set_index("Date")["Greenium"].sort_index()
