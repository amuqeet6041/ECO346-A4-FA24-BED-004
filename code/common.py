"""Shared data, classes and map helpers for Q1.py - Q5.py (FA24-BED-004)."""
from pathlib import Path

import geopandas as gpd
import mapclassify as mc
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
FIGS = Path(__file__).resolve().parent.parent / "figures"
FIGS.mkdir(exist_ok=True)

# Albers equal-area, so a district's size on the page is proportional to its area
CRS = "+proj=aea +lat_1=25 +lat_2=35 +lat_0=30 +lon_0=70 +datum=WGS84 +units=m"
NOTE = ("Projection: Albers equal-area conic (standard parallels 25°N and 35°N, "
        "central meridian 70°E). Survey weights: hhweight.")
SOURCE = "PSLM 2019–20 (Pakistan Bureau of Statistics)"
GRAY = "#b0b0b0"
PALETTE = [matplotlib.colormaps["YlGnBu"](v) for v in (0.04, 0.27, 0.50, 0.73, 1.0)]
OWN_BINS = [0, 3, 7, 15]  # upper class limits; the last class ends at the maximum


# ---------- data ----------
hh = pd.read_csv(BASE + "pslm_hh_subset.csv")
codes = pd.read_csv(BASE + "geo/pslm2019_district_codes.csv")
geo = gpd.read_file(BASE + "geo/pak_districts_pslm2019.gpkg")

N = 4  # last three digits of the registration number
focus = codes.iloc[(N - 1) % 126].dist_code

valid = hh.dropna(subset=["hh_inc_remit_for"]).copy()  # missing values leave every share
valid["yes"] = valid.hh_inc_remit_for > 0
valid["w_yes"] = valid.yes * valid.hhweight
valid["w2"] = valid.hhweight ** 2
s = valid.groupby("dist_code")[["w_yes", "hhweight", "w2", "yes"]].sum()
d = pd.DataFrame({
    "share": 100 * s.w_yes / s.hhweight,
    "n": hh.groupby("dist_code").size(),  # all households in the file
    "recipients": s.yes,
    "n_eff": s.hhweight ** 2 / s.w2,  # Kish effective sample size
})

m = geo.merge(d, how="left", left_on="dist_code", right_index=True).to_crs(CRS)
assert len(d) == 126 and m.share.notna().sum() == 126
assert set(d.index) == set(codes.dist_code)

# ---------- classification ----------
x = d.share.to_numpy()
quantile_breaks = np.quantile(x, np.linspace(0, 1, 6))
fj_bins = mc.FisherJenks(x, k=5).bins
own_bins = np.array(OWN_BINS + [x.max()])
for col, bins in (("fj", fj_bins), ("own", own_bins)):
    d[col] = np.searchsorted(bins, d.share, side="left") + 1  # 1 = lowest
    m[col] = m.dist_code.map(d[col])


def labels(bins, zero_class):
    out = ["0 (exactly zero)" if zero_class else f"0 – {bins[0]:.2f}"]
    lo = bins[0]
    for hi in bins[1:]:
        out.append(f">{lo:.2f} – {hi:.2f}")
        lo = hi
    return out


# shortcut: Wilson interval on the Kish effective n ignores PSU clustering, so it is
# too narrow; use a design-based (survey package) interval for inference.
z, ph, ne = 1.96, d.share / 100, d.n_eff
mid = (ph + z**2 / (2 * ne)) / (1 + z**2 / ne)
half = z * np.sqrt(ph * (1 - ph) / ne + z**2 / (4 * ne**2)) / (1 + z**2 / ne)
d["lo"], d["hi"] = 100 * (mid - half).clip(lower=0), 100 * (mid + half)
d["name"] = d.index.map(geo.dropna(subset=["dist_code"]).set_index("dist_code").district)


# ---------- map helpers ----------
def draw(ax, gdf, col, title, small=True):
    gdf[gdf[col].isna()].plot(ax=ax, color=GRAY, edgecolor="#555555", linewidth=0.3)
    have = gdf[gdf[col].notna()]
    have.plot(ax=ax, color=[PALETTE[int(c) - 1] for c in have[col]],
              edgecolor="#555555", linewidth=0.3)
    for name, text in (("Gilgit-Baltistan", "not surveyed"),
                       ("Azad Jammu and Kashmir", "not\nsurveyed")):
        p = geo[geo.district == name].to_crs(CRS).representative_point().iloc[0]
        ax.text(p.x, p.y, text, ha="center", va="center", fontsize=7)
    if small:
        pts = m[m.n < 50].representative_point()
        ax.plot(pts.x, pts.y, "X", color="#e31a1c", markeredgecolor="white",
                markersize=7, linestyle="none")
    ax.set_title(title, fontsize=10)
    ax.set_axis_off()


def legend(ax, names, small=True):
    h = [Patch(facecolor=c, edgecolor="#555555", label=n) for c, n in zip(PALETTE, names)]
    h.append(Patch(facecolor=GRAY, edgecolor="#555555", label="not surveyed"))
    if small:
        h.append(Line2D([], [], marker="X", color="#e31a1c", linestyle="none",
                        label="fewer than 50 households"))
    ax.legend(handles=h, title="% of households", loc="upper left",
              fontsize=8, title_fontsize=8, frameon=False)


def save(fig, name, title, note=NOTE):
    fig.suptitle(title, fontsize=13, fontweight="bold")
    fig.text(0.5, 0.01, note, ha="center", fontsize=8)
    fig.savefig(FIGS / name, bbox_inches="tight")
    plt.close(fig)


TITLE = f"Households receiving foreign remittances (%), 2019–20\nSource: {SOURCE}"
own_names, fj_names = labels(own_bins, True), labels(fj_bins, False)


def heading(text):
    print(f"\n{'=' * 72}\n{text}\n{'=' * 72}")


def table(df, **kwargs):
    print(df.to_string(**kwargs))
