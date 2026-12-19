"""Q3: province against district"""
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from common import (TITLE, d, draw, geo, heading, legend, m, own_bins, own_names, save,
                    table, valid)

# Q3: province against district on one scale
v = valid.merge(geo[["dist_code", "pslm_prov"]].dropna(), on="dist_code")
assert len(v) == len(valid)
p = v.groupby("pslm_prov")[["w_yes", "hhweight"]].sum()
prov = 100 * p.w_yes / p.hhweight
PROV = {1: "Khyber Pakhtunkhwa", 2: "Punjab (incl. Islamabad)", 3: "Sindh", 4: "Balochistan"}

surveyed = m[m.in_pslm == 1].dissolve("pslm_prov").reset_index()
surveyed["own"] = np.searchsorted(own_bins, surveyed.pslm_prov.map(prov)) + 1
pmap = pd.concat([surveyed, m[m.in_pslm == 0].assign(own=np.nan)])

fig, axes = plt.subplots(1, 2, figsize=(14, 7))
draw(axes[0], pmap, "own", "A. Four provinces", small=False)
for _, r in surveyed.iterrows():
    pt = r.geometry.representative_point()
    dx = -250_000 if r.pslm_prov == 1 else 0  # keep the KP label off the "not surveyed" text
    axes[0].text(pt.x + dx, pt.y, f"{PROV[r.pslm_prov].split(' (')[0]}\n{prov[r.pslm_prov]:.1f}%",
                 ha="center", fontsize=8,
                 bbox=dict(facecolor="white", alpha=0.85, edgecolor="none"))
draw(axes[1], m, "own", "B. 126 districts", small=True)
legend(axes[0], own_names, small=False)
legend(axes[1], own_names)
save(fig, "q3_province_vs_district.svg", TITLE)

heading("Q3.1  Weighted provincial shares")
for code, value in prov.items():
    print(f"{PROV[code]:<28}{value:>6.1f}%")

heading("Q3.3  Districts furthest from their province average (% of households)")
code = v.groupby("dist_code").pslm_prov.first()
gap = d.assign(province=code.map(PROV), province_avg=code.map(prov))
gap["difference"] = gap.share - gap.province_avg
gap = gap.loc[gap.difference.abs().sort_values(ascending=False).index[:8]]
table(gap[["name", "province", "share", "province_avg", "difference"]], index=False,
      float_format="{:.1f}".format)
print("\nFigure saved: figures/q3_province_vs_district.svg")
