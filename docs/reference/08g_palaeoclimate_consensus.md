# Climate research participation and institutional output

[Return to the lesson](../../notebooks/hsf/08g_palaeoclimate_consensus.ipynb).

Publication and citation rankings describe research participation. They do not measure scientific agreement about climate mechanisms or attribution.

## 6. Who studies climate change? The 2021 Highly Cited Researchers hot list
A published bibliometric ranking (Reuters' 2021 climate "Hot List",
based on citation counts) of the 1,000 most-cited climate researchers
worldwide, with their institution and country.


```python
hotlist = pd.read_excel(f"{DATA_DIR}/chap8_hotlist_2021.xlsx")

named_researchers = [
    "Philippe Ciais",
    "Gerald A Meehl",
    "Pete Smith",
    "Richard A Houghton",
    "Richard S J Tol",
    "William D Nordhaus",
    "Phil D Jones*",
    "Filippo Giorgi",
    "Klaus Hasselmann",
    "Syukuro Manabe",
]
top30 = hotlist.iloc[:30]
named = hotlist[hotlist["Name"].isin(named_researchers)]
print("Top 30 most-cited climate researchers, plus select Nobel/notable laureates:")
display(pd.concat([top30, named]).drop_duplicates())
```

```text
Top 30 most-cited climate researchers, plus select Nobel/notable laureates:
```

```text
     Ranking                        Name Gender                                        Institution        Location
0          1                Keywan Riahi      M  International Institute for Applied Systems An...         Austria
1          2       Anthony A Leiserowitz      M                                    Yale University   United States
2          3       Pierre Friedlingstein      M                               University of Exeter  United Kingdom
3          4     Detlef Peter Van Vuuren      M                                 Utrecht University     Netherlands
4          5              James E Hansen      M                                Columbia University   United States
5          6                 Petr Havlík      M  International Institute for Applied Systems An...         Austria
6          7         Edward Wile Maibach      M                            George Mason University   United States
7          8            Josep G Canadell      M  Commonwealth Scientific and Industrial Researc...       Australia
8          9  Sonia Isabelle Seneviratne      F                                         ETH Zurich     Switzerland
9         10               Mario Herrero      M  Commonwealth Scientific and Industrial Researc...       Australia
10        11              David B Lobell      M                                Stanford University   United States
11        12        Carlos Manuel Duarte      M  King Abdullah University of Science and Techno...    Saudi Arabia
12        13           Kevin E Trenberth      M           National Center for Atmospheric Research   United States
13        14             Stephen A Sitch      M                               University of Exeter  United Kingdom
14        14               Glen P Peters      M  Center for International Climate and Environme...          Norway
15        16        Ove I Hoegh-Guldberg      M                           University of Queensland       Australia
16        17        Richard Arthur Betts      M                                         Met Office  United Kingdom
17        18       Michael G Oppenheimer      M                               Princeton University   United States
18        18          William Neil Adger      M                               University of Exeter  United Kingdom
19        20     William Wai Lung Cheung      M                     University of British Columbia          Canada
20        21                 Peter M Cox      M                               University of Exeter  United Kingdom
21        21         Christopher B Field      M                                Stanford University   United States
22        23         Shinichiro Fujimori      M                                   Kyoto University           Japan
23        23              Elmar Kriegler      M      Potsdam Institute for Climate Impact Research         Germany
24        25       Yadvinder Singh Malhi      M                               University of Oxford  United Kingdom
25        26                Ken Caldeira      M  Carnegie Institution for Science's Department ...   United States
26        27              Chris D Thomas      M                                 University of York  United Kingdom
27        28         Stéphane Hallegatte      M                                         World Bank   United States
28        28               Andy P Haines      M       London School of Hygiene & Tropical Medicine  United Kingdom
29        30         Michael Obersteiner      M  International Institute for Applied Systems An...         Austria
39        40              Philippe Ciais      M  Laboratoire des Sciences du Climat et de l'Env...          France
46        47              Gerald A Meehl      M           National Center for Atmospheric Research   United States
74        75                  Pete Smith      M                             University of Aberdeen  United Kingdom
114      114          Richard A Houghton      M                         Woods Hole Research Center   United States
163      164             Richard S J Tol      M                                       VU Amsterdam     Netherlands
172      173          William D Nordhaus      M                                    Yale University   United States
239      240               Phil D Jones*      M                          University of East Anglia  United Kingdom
337      338              Filippo Giorgi      M       International Centre for Theoretical Physics           Italy
638      639            Klaus Hasselmann      M               Max Planck Institute for Meteorology         Germany
754      755              Syukuro Manabe      M                               Princeton University   United States
```

```python
inst_counts = hotlist["Institution"].value_counts().reset_index()
inst_counts.columns = ["Institution", "Count"]
inst_counts["Location"] = inst_counts["Institution"].map(
    hotlist.drop_duplicates("Institution").set_index("Institution")["Location"]
)
print("Top 21 institutions by number of listed researchers:")
display(inst_counts.head(21))
```

```text
Top 21 institutions by number of listed researchers:
```

```text
                                          Institution  Count        Location
0       Potsdam Institute for Climate Impact Research     14         Germany
1                               University of Reading     13  United Kingdom
2                    Institute of Atmospheric Physics     13           China
3                                  Utrecht University     12     Netherlands
4                                          Met Office     12  United Kingdom
5            National Center for Atmospheric Research     11   United States
6                                 Columbia University     10   United States
7                                          ETH Zurich     10     Switzerland
8   Laboratoire des Sciences du Climat et de l'Env...     10          France
9   International Institute for Applied Systems An...      9         Austria
10                            University of Melbourne      9       Australia
11                                University of Leeds      9  United Kingdom
12              Geophysical Fluid Dynamics Laboratory      9   United States
13               Max Planck Institute for Meteorology      9         Germany
14              Pacific Northwest National Laboratory      8   United States
15                   Lamont-Doherty Earth Observatory      8   United States
16              Massachusetts Institute of Technology      8   United States
17                           University of Washington      8   United States
18                   Wageningen University & Research      8     Netherlands
19                                University of Tokyo      8           Japan
20                               University of Bremen      8         Germany
```

```python
loc_counts = hotlist["Location"].value_counts().reset_index()
loc_counts.columns = ["Location", "Count"]
loc_counts["Percent"] = 100 * loc_counts["Count"] / loc_counts["Count"].sum()
loc_counts["Cumulative"] = loc_counts["Percent"].cumsum()
print("Top 16 countries by number of listed researchers:")
display(loc_counts.head(16).round(1))
```

```text
Top 16 countries by number of listed researchers:
```

```text
          Location  Count  Percent  Cumulative
0    United States    292     29.3        29.3
1   United Kingdom    112     11.3        40.6
2          Germany     91      9.1        49.7
3            China     87      8.7        58.5
4        Australia     74      7.4        65.9
5           France     40      4.0        69.9
6      Netherlands     39      3.9        73.9
7           Canada     37      3.7        77.6
8            Japan     30      3.0        80.6
9      Switzerland     28      2.8        83.4
10           Spain     22      2.2        85.6
11           Italy     20      2.0        87.6
12          Norway     13      1.3        88.9
13         Denmark     12      1.2        90.2
14     South Korea     12      1.2        91.4
15         Austria     10      1.0        92.4
```

```python
selected_institutions = [
    "Potsdam Institute for Climate Impact Research",
    "International Institute for Applied Systems Analysis",
    "Laboratoire des Sciences du Climat et de l'Environnement",
    "National Center for Atmospheric Research",
    "Geophysical Fluid Dynamics Laboratory",
    "University of Reading",
]
print("Listed researchers at six major climate-research institutions:")
display(
    hotlist[hotlist["Institution"].isin(selected_institutions)].sort_values(
        ["Institution", "Ranking"]
    )
)

print("\nListed researchers based in France:")
display(hotlist[hotlist["Location"] == "France"].sort_values("Ranking"))
```

```text
Listed researchers at six major climate-research institutions:
```

```text
     Ranking                  Name Gender                            Institution        Location
49        49     Thomas L Delworth      M  Geophysical Fluid Dynamics Laboratory   United States
91        92  Larry Wayne Horowitz      M  Geophysical Fluid Dynamics Laboratory   United States
135      135      Thomas R Knutson      M  Geophysical Fluid Dynamics Laboratory   United States
174      175          John P Dunne      M  Geophysical Fluid Dynamics Laboratory   United States
235      236   Andrew T Wittenberg      M  Geophysical Fluid Dynamics Laboratory   United States
..       ...                   ...    ...                                    ...             ...
356      357     Keith Peter Shine      M                  University of Reading  United Kingdom
472      472  Richard Philip Allan      M                  University of Reading  United Kingdom
528      529          Buwen W Dong      M                  University of Reading  United Kingdom
541      541        Eric Guilyardi      M                  University of Reading  United Kingdom
546      547   Lennart O Bengtsson      M                  University of Reading  United Kingdom

[66 rows x 5 columns]
```

```text

Listed researchers based in France:
```

```text
     Ranking                     Name Gender                                        Institution Location
39        40           Philippe Ciais      M  Laboratoire des Sciences du Climat et de l'Env...   France
59        60        Wilfried Thuiller      M     French National Centre for Scientific Research   France
67        68             Laurent Bopp      M                           École Normale Supérieure   France
101      102            Nicolas Viovy      M  Laboratoire des Sciences du Climat et de l'Env...   France
154      155          Olivier Boucher      M                      Institut Pierre-Simon Laplace   France
158      159  Valérie Masson-Delmotte      F  Laboratoire des Sciences du Climat et de l'Env...   France
205      206          Jonathan Lenoir      M                 University of Picardie Jules Verne   France
214      215       Henri Weimerskirch      M               Centre d'Etudes Biologiques de Chizé   France
229      230           Robert Vautard      M  Laboratoire des Sciences du Climat et de l'Env...   France
238      239      Frédéric Chevallier      M  Laboratoire des Sciences du Climat et de l'Env...   France
287      288          Wolfgang Cramer      M  Mediterranean Institute of Marine and Terrestr...   France
343      344            Sandrine Bony      F     French National Centre for Scientific Research   France
353      354           Sylvain Delzon      M                             University of Bordeaux   France
366      367   Jean-François Soussana      M  French National Institute for Agricultural Res...   France
383      384          Gerhard Krinner      M     French National Centre for Scientific Research   France
412      413             Michel Déqué      M                             University of Toulouse   France
433      434      Christophe Barbraud      M               Centre d'Etudes Biologiques de Chizé   France
459      460             Edouard Bard      M  Centre for Research and Teaching in Environmen...   France
512      513             Samuel Somot      M                             University of Toulouse   France
540      541        Pascale Braconnot      F                         University of Paris-Saclay   France
580      581           Laurent Terray      M                             University of Toulouse   France
588      589              Jean Jouzel      M  Laboratoire des Sciences du Climat et de l'Env...   France
615      616        Grégory Beaugrand      M        Laboratoire d’Océanologie et de Géosciences   France
648      649          Philippe Peylin      M  Laboratoire des Sciences du Climat et de l'Env...   France
667      668            Masa Kageyama      M  Laboratoire des Sciences du Climat et de l'Env...   France
713      714               Joël Guiot      M  Centre for Research and Teaching in Environmen...   France
828      829               Laurent Li      M              Laboratoire de Météorologie Dynamique   France
850      851           Hervé Douville      M                             University of Toulouse   France
853      853            Rob B Dellink      M  Organisation For Economic Co-Operation and Dev...   France
852      853     Claude J Frankignoul      M                                Sorbonne University   France
856      856         Jérôme G Vialard      M                                Sorbonne University   France
859      860          Gilles Ramstein      M  Laboratoire des Sciences du Climat et de l'Env...   France
865      866       Matthieu Lengaigne      M                                Sorbonne University   France
883      884           Gurvan V Madec      M                                Sorbonne University   France
900      901              Pascal Yiou      M  Laboratoire des Sciences du Climat et de l'Env...   France
936      936         Sébastien Masson      M                                Sorbonne University   France
959      960  Marie-Alexandrine Sicre      F                                Sorbonne University   France
962      963            Vincent Moron      M  Centre for Research and Teaching in Environmen...   France
969      970          Aurore Voldoire      F                             University of Toulouse   France
977      978         Bertrand Chapron      M  French Research Institute for Exploitation of ...   France
```

## 7. Institutional research output: the Nature Index, 2016-2023
The Nature Index tracks each institution's contribution to papers
published in a curated set of high-quality natural-science journals. This
section compares the institutional ranking in 2016 against the ranking in
2023, showing how much (or little) the leaderboard has shifted over eight
years.


```python
nature_idx = pd.read_excel(
    f"{DATA_DIR}/chap8_nature_index_2016_2023.xlsx", sheet_name="aggregation", header=None
)
years = list(range(2016, 2024))
nature_idx.columns = ["Institution"] + [f"rank_{y}" for y in years] + [f"share_{y}" for y in years]
nature_idx = nature_idx.dropna(subset=["Institution"]).reset_index(drop=True)

by_2016 = nature_idx.sort_values("rank_2016")[
    ["Institution", "rank_2016", "rank_2023", "share_2016", "share_2023"]
]
print("Top 20 institutions ranked by 2016 Nature Index position:")
display(by_2016.head(20))

by_2023 = nature_idx.sort_values("rank_2023")[
    ["Institution", "rank_2016", "rank_2023", "share_2016", "share_2023"]
]
print("\nTop 20 institutions ranked by 2023 Nature Index position:")
display(by_2023.head(20))
```

```text
Top 20 institutions ranked by 2016 Nature Index position:
```

```text
                                          Institution  rank_2016  rank_2023  share_2016  share_2023
0            Chinese Academy of Sciences (CAS), China        1.0        1.0      166.53      402.91
2   Helmholtz Association of German Research Centr...        2.0        3.0      140.63      110.58
5   French National Centre for Scientific Research...        3.0        6.0      107.68       87.89
8   National Aeronautics and Space Administration ...        4.0        9.0       95.55       70.85
9   Swiss Federal Institute of Technology Zurich (...        5.0       10.0       86.99       68.72
30  U.S. Geological Survey (USGS), United States o...        6.0       31.0       76.68       39.25
25  University of Colorado Boulder (CU-Boulder), U...        7.0       26.0       74.17       44.72
23  University of California, Berkeley (UC Berkele...        8.0       24.0       72.59       45.77
19  Stanford University, United States of America ...        9.0       20.0       67.95       49.50
14  California Institute of Technology (Caltech), ...       10.0       15.0       66.53       58.83
16  National Oceanic and Atmospheric Administratio...       11.0       17.0       63.96       57.83
21  Columbia University in the City of New York (C...       12.0       22.0       62.27       47.08
20  University of Washington (UW), United States o...       13.0       21.0       50.62       48.47
28  University of California, San Diego (UC San Di...       14.0       29.0       48.50       42.17
49            The University of Tokyo (UTokyo), Japan       15.0       50.0       45.40       29.54
3                      Peking University (PKU), China       16.0        4.0       44.32       93.22
26  The University of Texas at Austin (UT Austin),...       17.0       27.0       44.13       42.41
35       The University of Queensland (UQ), Australia       18.0       36.0       43.15       34.13
1                     Nanjing University (NJU), China       19.0        2.0       41.85      113.81
31  Massachusetts Institute of Technology (MIT), U...       20.0       32.0       41.10       38.74
```

```text

Top 20 institutions ranked by 2023 Nature Index position:
```

```text
                                          Institution  rank_2016  rank_2023  share_2016  share_2023
0            Chinese Academy of Sciences (CAS), China        1.0        1.0      166.53      402.91
1                     Nanjing University (NJU), China       19.0        2.0       41.85      113.81
2   Helmholtz Association of German Research Centr...        2.0        3.0      140.63      110.58
3                      Peking University (PKU), China       16.0        4.0       44.32       93.22
4   University of Chinese Academy of Sciences (UCA...        NaN        5.0         NaN       88.83
5   French National Centre for Scientific Research...        3.0        6.0      107.68       87.89
6                Sun Yat-sen University (SYSU), China        NaN        7.0         NaN       87.42
7                            Tongji University, China       60.0        8.0       24.46       79.85
8   National Aeronautics and Space Administration ...        4.0        9.0       95.55       70.85
9   Swiss Federal Institute of Technology Zurich (...        5.0       10.0       86.99       68.72
10                   Zhejiang University (ZJU), China        NaN       11.0         NaN       65.02
11  University of Science and Technology of China ...       74.0       12.0       21.57       62.29
12       China University of Geosciences (CUG), China        NaN       13.0         NaN       62.21
13   China Meteorological Administration (CMA), China      100.0       14.0       17.30       61.38
14  California Institute of Technology (Caltech), ...       10.0       15.0       66.53       58.83
15         Ministry of Natural Resources (MNR), China        NaN       16.0         NaN       58.06
16  National Oceanic and Atmospheric Administratio...       11.0       17.0       63.96       57.83
17                         Tsinghua University, China       53.0       18.0       26.60       57.23
18  Southern University of Science and Technology ...        NaN       19.0         NaN       49.83
19  Stanford University, United States of America ...        9.0       20.0       67.95       49.50
```
