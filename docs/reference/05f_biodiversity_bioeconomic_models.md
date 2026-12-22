# Additional biodiversity indicators and financing examples

[Return to the lesson](../../notebooks/hsf/05f_biodiversity_bioeconomic_models.ipynb).

## 6. Global rhinoceros population, by species
Data: `chap5_rhinoceros_data.xlsx` (Our World in Data, six rhino
species/subspecies population series, interpolated onto a common annual
grid).


```python
xl = pd.ExcelFile(f"{DATA_DIR}/chap5_rhinoceros_data.xlsx")
sheets = xl.sheet_names
t_rh = np.arange(1960, 2022)
rhinos = np.full((len(t_rh), len(sheets)), np.nan)
labels_rh = []
for i, s in enumerate(sheets):
    df = xl.parse(s)
    df.columns = ["Entity", "Code", "Year", "Population"]
    df = df.dropna(subset=["Year", "Population"]).sort_values("Year")
    labels_rh.append(df.columns[3])
    rhinos[:, i] = np.interp(t_rh, df["Year"], df["Population"])

labels_rh = [s.replace("-", " ").title() for s in sheets]
colors6 = [color_blue, color_red, color_green, color_violet, color_teal, color_black]

fig, ax = plt.subplots(figsize=(9, 5))
bottom = np.zeros(len(t_rh))
for i in range(6):
    ax.bar(t_rh, rhinos[:, i], bottom=bottom, color=colors6[i], width=0.8, label=labels_rh[i])
    bottom += rhinos[:, i]
ax.set_xlabel("Year")
ax.set_ylabel("Rhino population")
ax.set_xlim(1959, 2022)
ax.set_ylim(0, 1.1e5)
handles, labs = ax.get_legend_handles_labels()
ax.legend(handles[::-1], labs[::-1], fontsize=9, loc="center left", bbox_to_anchor=(1.0, 0.5))
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
plt.tight_layout()
plt.show()
```

![Additional biodiversity indicators and financing examples](figures/05f_biodiversity_bioeconomic_models-1-0.png)

## 7. The Biodiversity Intactness Index (BII), 2001 vs. 2012
Data: `chap5_biodiversity_depalma_bii.xlsx` (De Palma et al., mean
modeled BII by country/region and year), for three groups of countries:
South America, Central/West Africa, and Southeast/South Asia.


```python
bii = pd.read_excel(f"{DATA_DIR}/chap5_biodiversity_depalma_bii.xlsx")

groups = {
    "South America": ["ARG", "BOL", "BRA", "CHL", "COL", "CUB", "PER", "PRY"],
    "Central/West Africa": ["CIV", "CMR", "COD", "COG", "GAB", "LBR", "SLE", "TGO"],
    "Southeast/South Asia": ["CHN", "KHM", "IDN", "IND", "LAO", "MYS", "THA", "VNM"],
}

rows = []
for group_name, isos in groups.items():
    for iso in isos:
        sub = bii[bii["Region"] == iso]
        bii_2001 = sub.loc[sub["Year"] == 2001, "Mean"].iloc[0]
        bii_2012 = sub.loc[sub["Year"] == 2012, "Mean"].iloc[0]
        rows.append(
            {
                "Group": group_name,
                "ISO3": iso,
                "BII 2001 (%)": 100 * bii_2001,
                "BII 2012 (%)": 100 * bii_2012,
                "Change (%)": 100 * (bii_2012 / bii_2001 - 1),
            }
        )

bii_table = pd.DataFrame(rows).set_index(["Group", "ISO3"])
bii_table.round(1)
```

```text
                           BII 2001 (%)  BII 2012 (%)  Change (%)
Group                ISO3
South America        ARG           48.3          46.4        -3.8
                     BOL           72.8          71.2        -2.2
                     BRA           82.7          80.7        -2.4
                     CHL           14.6          16.1        10.2
                     COL           81.2          80.0        -1.4
                     CUB           18.0          19.3         7.8
                     PER           88.2          87.5        -0.8
                     PRY           58.2          53.0        -8.9
Central/West Africa  CIV           57.0          41.9       -26.4
                     CMR           79.7          79.3        -0.5
                     COD           84.2          83.2        -1.2
                     COG           89.7          88.8        -1.1
                     GAB           87.9          87.3        -0.7
                     LBR           72.6          72.8         0.3
                     SLE           60.2          57.2        -4.9
                     TGO           58.7          57.7        -1.8
Southeast/South Asia CHN           38.6          36.4        -5.5
                     KHM           41.2          34.5       -16.2
                     IDN           75.8          70.4        -7.1
                     IND           13.3          13.0        -1.5
                     LAO           64.5          61.3        -4.9
                     MYS           79.6          70.5       -11.4
                     THA           31.0          29.7        -4.2
                     VNM           39.5          38.2        -3.4
```

## 8. Marine-protected-area blended finance & ecosystem-service value ranges
Stylized blended-finance return decomposition for a marine protected
area investment, and IPBES/TEEB-style ranges of ecosystem-service value
estimates from two meta-analyses (values per hectare; aggregate global
values in USD bn) — report-derived summary statistics hardcoded here, no
underlying dataset file.


```python
data_43b = np.array(
    [
        [1, 0.25, 0.90, 0.10, 0.29],
        [2, 0.50, 0.90, 0.25, 0.29],
        [3, 0.80, 0.80, 0.25, 0.29],
        [4, 0.75, 0.80, 0.20, 0.29],
    ]
)
w_s, pi_s, c_s, varphi_s, m_s = data_43b.T
T_return = pi_s * w_s * c_s
R_return = varphi_s * w_s * c_s * m_s
table_43b = pd.DataFrame(
    {"Tranche return T": T_return, "Tranche return R": R_return},
    index=[f"Tranche {int(i)}" for i in w_s],
)
table_43b.loc["Total"] = table_43b.sum()
table_43b.round(3)
```

```text
           Tranche return T  Tranche return R
Tranche 1             0.225             0.026
Tranche 2             0.900             0.130
Tranche 3             1.920             0.174
Tranche 4             2.400             0.186
Total                 5.445             0.516
```

```python
def midpoint_table(data, col_labels):
    lower, upper = data[:, 0], data[:, 1]
    mid = 0.5 * (lower + upper)
    pct = 100 * mid / mid.sum()
    out = pd.DataFrame(
        {col_labels[0]: lower, col_labels[1]: upper, "Midpoint": mid, "Share of total (%)": pct}
    )
    out.loc["Total"] = out.sum()
    return out.round(1)


data_44a = np.array(
    [
        [74.6, 77.7],
        [26.9, 26.9],
        [6.3, 9.2],
        [5.5, 8.2],
        [4.0, 9.7],
        [3.8, 6.3],
        [1.7, 3.5],
        [0.8, 1.4],
    ]
)
print("Ecosystem-service value estimates, per hectare (USD '000/ha/year):")
midpoint_table(data_44a, ["Low estimate", "High estimate"])
```

```text
Ecosystem-service value estimates, per hectare (USD '000/ha/year):
```

```text
       Low estimate  High estimate  Midpoint  Share of total (%)
0              74.6           77.7      76.2                57.1
1              26.9           26.9      26.9                20.2
2               6.3            9.2       7.8                 5.8
3               5.5            8.2       6.8                 5.1
4               4.0            9.7       6.8                 5.1
5               3.8            6.3       5.0                 3.8
6               1.7            3.5       2.6                 2.0
7               0.8            1.4       1.1                 0.8
Total         123.6          142.9     133.2               100.0
```

```python
data_44b = np.array(
    [
        [315, 420],
        [149, 192],
        [81, 81],
        [73, 73],
        [36, 84],
        [27, 37],
        [23, 47],
        [19, 32],
    ]
)
print("Ecosystem-service value estimates, global aggregate (USD bn/year):")
midpoint_table(data_44b, ["Low estimate", "High estimate"])
```

```text
Ecosystem-service value estimates, global aggregate (USD bn/year):
```

```text
       Low estimate  High estimate  Midpoint  Share of total (%)
0             315.0          420.0     367.5                43.5
1             149.0          192.0     170.5                20.2
2              81.0           81.0      81.0                 9.6
3              73.0           73.0      73.0                 8.6
4              36.0           84.0      60.0                 7.1
5              27.0           37.0      32.0                 3.8
6              23.0           47.0      35.0                 4.1
7              19.0           32.0      25.5                 3.0
Total         723.0          966.0     844.5               100.0
```

## 9. The mitigation hierarchy (no-net-loss)
A schematic of the biodiversity mitigation hierarchy — avoid, minimize,
restore, offset — showing how each stage of a "no net loss" strategy
progressively narrows the residual biodiversity impact of a raw project
footprint, down to net gain in the best case.


```python
colors_45 = [color_red, color_violet, "#b8860b", color_blue, "#2e8b57", color_green]
alpha = 0.8

fig, ax = plt.subplots(figsize=(9, 5.5))


def patch(x_lo, x_hi, y_lo, y_hi, c):
    ax.fill_between([x_lo, x_hi], y_lo, y_hi, color=c, alpha=alpha, linewidth=0)


# Patch 1: raw impact only
patch(0.6, 1.4, -100, 0, colors_45[0])
# Patch 2: raw impact (avoid applied)
patch(1.6, 2.4, -80, 0, colors_45[0])
patch(1.6, 2.4, -100, -80, colors_45[1])
# Patch 3: + minimize
patch(2.6, 3.4, -50, 0, colors_45[0])
patch(2.6, 3.4, -100, -80, colors_45[1])
patch(2.6, 3.4, -80, -50, colors_45[2])
# Patch 4: + restore
patch(3.6, 4.4, -20, 0, colors_45[0])
patch(3.6, 4.4, -100, -80, colors_45[1])
patch(3.6, 4.4, -80, -50, colors_45[2])
patch(3.6, 4.4, -50, -20, colors_45[3])
# Patch 5: + offset (no net loss)
patch(5.6, 6.4, -20, 0, colors_45[4])
# Patch 6: + offset, net gain
patch(6.6, 7.4, -20, 0, colors_45[4])
patch(6.6, 7.4, 0, 30, colors_45[5])

line = ax.axhline(0, color=color_black, lw=2.0, label="No net loss")

from matplotlib.patches import Patch

legend_handles = [
    line,
    Patch(color=colors_45[0], alpha=alpha, label="Raw impact"),
    Patch(color=colors_45[1], alpha=alpha, label="Avoid"),
    Patch(color=colors_45[2], alpha=alpha, label="Minimize"),
    Patch(color=colors_45[3], alpha=alpha, label="Restore"),
    Patch(color=colors_45[4], alpha=alpha, label="Offset"),
    Patch(color=colors_45[5], alpha=alpha, label="Offset (net gain)"),
]
ax.legend(handles=legend_handles, fontsize=9, loc="center left", bbox_to_anchor=(1.0, 0.4))

ax.set_ylabel("Biodiversity impact")
ax.set_xlim(0, 7.4)
ax.set_ylim(-100, 40)
ax.set_xticks([])
ax.grid(axis="y")
ax.spines["bottom"].set_position("zero")
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
plt.tight_layout()
plt.show()
```

![Additional biodiversity indicators and financing examples](figures/05f_biodiversity_bioeconomic_models-9-0.png)

### Interpretation

Harvest and ecological interactions change both equilibrium stocks and recovery dynamics. Natural-capital valuation also depends on timing, discounting and the option to delay an irreversible harvest.
