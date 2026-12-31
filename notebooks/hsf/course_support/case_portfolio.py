"""Fictional company and disclosure inputs for numerical foundations and Chapters 9 and 14."""

import pandas as pd


def portfolio_case() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return fresh company data and dated annual filings with emissions in tCO₂e.

    Sales and market values stay fixed. All quantities use the same reporting
    boundary. The 2024 Aster filing arrives five months after its peers.
    """
    companies = pd.DataFrame(
        {
            "Sector": ["Power", "Power", "Industry", "Industry", "Services", "Services"],
            "ESG score": [44, 75, 53, 78, 70, 81],
            "Sales ($m)": [900, 600, 750, 850, 300, 500],
            "Equity value ($m)": [1400, 920, 1150, 1680, 680, 1250],
        },
        index=pd.Index(["Aster", "Birch", "Cedar", "Dune", "Elm", "Fir"], name="Issuer"),
    )
    annual_intensity = {
        2022: [520, 200, 320, 150, 70, 30],
        2023: [500, 175, 300, 140, 70, 30],
        2024: [190, 160, 290, 145, 65, 30],
    }
    reports = []
    for year, values in annual_intensity.items():
        for name, intensity in zip(companies.index, values, strict=True):
            month = 9 if (year, name) == (2024, "Aster") else 4
            published = pd.Timestamp(year + 1, month, 15)
            tonnes = intensity * companies.loc[name, "Sales ($m)"]
            reports.append((name, year, published, tonnes))
    filings = pd.DataFrame(reports, columns=["Issuer", "Year", "Published", "Emissions"])
    return companies, filings
