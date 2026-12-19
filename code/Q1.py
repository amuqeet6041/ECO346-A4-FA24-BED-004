"""Q1: district shares and the join"""
from common import BASE, d, heading, hh, m, table

heading("Q1.1  Weighted share receiving foreign remittances, 126 districts")
out = d.reset_index()[["dist_code", "name", "share", "n"]]
out.columns = ["dist_code", "district", "share_%", "households"]
table(out, index=False, formatters={"share_%": "{:.2f}".format})

heading("Q1.2  Join to the district map on dist_code")
print(f"Map units in the file                  : {len(m)}")
print(f"Map units receiving a value            : {m.share.notna().sum()}")
print(f"Districts with fewer than 50 households: {(d.n < 50).sum()}")
print(f"Districts with a share of exactly zero : {(d.share == 0).sum()}")
print(f"\nHouseholds with a missing value (left out of shares): {hh.hh_inc_remit_for.isna().sum()}")
