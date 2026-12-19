"""Q5: critique and redesign"""
import matplotlib.pyplot as plt
import numpy as np
from common import SOURCE, d, focus, heading, m, save

ranked = d.sort_values(["share", "n"], ascending=False)
fig, axes = plt.subplots(1, 3, figsize=(15, 12), sharex=True)
for ax, part, start in zip(axes, (ranked.iloc[i:i + 42] for i in (0, 42, 84)), (1, 43, 85)):
    y = np.arange(len(part))
    ax.hlines(y, part.lo, part.hi, color="#777777", linewidth=1.2)
    ax.scatter(part.share, y, s=26, zorder=3, edgecolor="black", linewidth=0.5,
               color=["#d95f02" if i == focus else "#225ea8" for i in part.index])
    ax.set_yticks(y, [f"{r['name']} (n={r.n:.0f})" + (" *" if r.n < 50 else "")
                      for _, r in part.iterrows()], fontsize=7.5)
    for tick, i in zip(ax.get_yticklabels(), part.index):
        if i == focus:
            tick.set_color("#d95f02")
            tick.set_fontweight("bold")
    ax.set_ylim(len(part) - 0.5, -0.5)
    ax.set_title(f"Ranks {start}–{start + len(part) - 1}", fontsize=10)
    ax.set_xlabel("% of households")
    ax.grid(axis="x", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(rect=(0, 0.03, 1, 0.95))
save(fig, "q5_redesign_intervals.svg",
     "Share of households receiving foreign remittances by district, with 95% intervals, "
     f"2019–20\nSource: {SOURCE}",
     "Dot: weighted share. Line: approximate 95% Wilson interval (Kish effective n; ignores "
     "clustering). * fewer than 50 households. Orange: focus district. Not a map, so no "
     "projection.\nNot surveyed: Gilgit-Baltistan, Azad Jammu and Kashmir, Panjgur, "
     "Jhal Magsi, Chagai, Zhob, Musakhel.")

heading("Q5  Three weaknesses of the Fisher-Jenks map (evidence)")
zero = d.share == 0
print(f"1. Sample size : shares rest on {d.n.min()} to {d.n.max()} households, "
      "yet are coloured alike.")
print(f"2. Classes     : class 1 holds {(d.fj == 1).sum()} of {len(d)} districts, "
      f"including all {zero.sum()} zeros.")
area = m.loc[m.share == 0].area.sum() / m.loc[m.share.notna()].area.sum()
print(f"3. Area bias   : zero-share districts cover {area:.0%} of the surveyed map area "
      f"but are {zero.mean():.0%} of districts.")
print("\nMost serious: 1. Redesign: every district with its sample size and 95% interval.")
print("Figure saved: figures/q5_redesign_intervals.svg")
