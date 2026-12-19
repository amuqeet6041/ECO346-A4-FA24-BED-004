"""Q2: quantile breakdown, own classes and Fisher-Jenks maps. Run: python code/Q2.py"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from common import (TITLE, d, draw, fj_bins, fj_names, heading, legend, m, own_bins,
                    own_names, quantile_breaks, save, table)

# Q2: own classification against Fisher-Jenks
fig, axes = plt.subplots(1, 2, figsize=(14, 7))
for ax, col, names, sub in ((axes[0], "own", own_names, "A. Own classes: zero kept separate"),
                            (axes[1], "fj", fj_names, "B. Fisher–Jenks, five classes")):
    draw(ax, m, col, sub)
    legend(ax, names)
save(fig, "q2_district_maps.svg", TITLE)

heading("Q2.1  Five-class quantile breaks (%)")
print("Breaks:", ", ".join(f"{b:.2f}" for b in quantile_breaks))
zeros = (d.share == 0).sum()
print(f"Problem: {zeros} of {len(d)} districts ({zeros / len(d):.0%}) are exactly zero, so the minimum "
      "and\nthe 20th percentile are both 0 and the first class has zero width.")
counts = np.bincount(np.searchsorted(quantile_breaks[1:], d.share), minlength=5)
print("Districts per class:", ", ".join(map(str, counts)), "(equal classes would be about 25)")

for heading_text, bins, col, names in (("Q2.2  Own classification", own_bins, "own", own_names),
                                       ("Q2.2  Fisher-Jenks", fj_bins, "fj", fj_names)):
    heading(heading_text)
    print("Break values (upper limits):", ", ".join(f"{b:.2f}" for b in bins))
    table(pd.DataFrame({"class": range(1, 6), "range_%": [n.replace("\u2013", "-") for n in names],
                        "districts": d[col].value_counts().sort_index().values}), index=False)

heading("Districts marked on both maps (fewer than 50 households)")
table(d[d.n < 50][["name", "n"]].rename(columns={"name": "district", "n": "households"}), index=False)
print("\nFigure saved: figures/q2_district_maps.svg")
