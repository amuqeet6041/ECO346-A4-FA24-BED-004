"""Q4: focus district"""
from common import N, d, focus, heading

f = d.loc[focus]
heading(f"Q4.1  Focus district: k = (({N} - 1) mod 126) + 1 = {(N - 1) % 126 + 1}")
print(f"District                      : {f['name']} (dist_code {focus})")
print(f"Share receiving remittances   : {f.share:.1f}%")
print(f"Households in the file        : {f.n:.0f}")
print(f"Fisher-Jenks class (1=lowest) : {f.fj:.0f} of 5")

heading("Q4.2  How much the sample can tell us")
print(f"Recipient households sampled  : {f.recipients:.0f} of {f.n:.0f}")
print(f"Approximate 95% interval      : {f.lo:.1f}% to {f.hi:.1f}%")
z = d.loc[d.share == 0, "hi"]
print(f"Zero-share districts          : {len(z)}; their upper 95% limits run "
      f"{z.min():.1f}% to {z.max():.1f}%")
print("So a sample share of zero does not show that no household receives money from abroad.")
