# Thermoplastic production

[Return to the lesson](../../notebooks/hsf/05d_biodiversity_land_use_food_systems.ipynb).

## 9. Global thermoplastic production
Data: `chap5_plastic_production.xlsx` (historical global thermoplastic
production, plus an IEA-style projection to 2050; the 2023 data point is
blanked out where the historical series and the projection scenario
disagree).


```python
plastic = pd.read_excel(
    f"{DATA_DIR}/chap5_plastic_production.xlsx", sheet_name="Thermoplastic_IEA", header=3
)
plastic = plastic[["Year", "Thermoplastics"]].dropna(subset=["Year"])
plastic["Year"] = plastic["Year"].astype(int)

y_1990 = plastic.loc[plastic["Year"] == 1990, "Thermoplastics"].iloc[0]
y_2020 = plastic.loc[plastic["Year"] == 2020, "Thermoplastics"].iloc[0]
y_2050 = plastic.loc[plastic["Year"] == 2050, "Thermoplastics"].iloc[0]

g1 = (y_2020 / y_1990) ** (1 / 30) - 1
g2 = (y_2050 / y_2020) ** (1 / 30) - 1
print(f"Annualized growth 1990-2020: {100 * g1:.2f}%")
print(f"Annualized growth (projected) 2020-2050: {100 * g2:.2f}%")

plastic = plastic.set_index("Year")["Thermoplastics"].copy()
plastic.loc[2023] = np.nan
hist = plastic[plastic.index <= 2023]
proj = plastic[plastic.index > 2023]

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(hist.index, hist.values, width=0.6, color=color_blue, label="Global production")
ax.bar(proj.index, proj.values, width=0.4, color=color_red, label="Projected production")
ax.set_xlabel("Year")
ax.grid(True)
ax.legend(loc="upper left", fontsize=9)
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
plt.tight_layout()
plt.show()
```

```text
Annualized growth 1990-2020: 4.55%
Annualized growth (projected) 2020-2050: 1.31%
```

![Thermoplastic production](figures/05d_biodiversity_land_use_food_systems-1-1.png)

### Interpretation

Production can grow through greater harvested area, higher yields, or both. Compare those changes with input use, food availability and land pressure; totals and per-capita measures describe different aspects of the food system.
