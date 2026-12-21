"""Regenerate the 0 hpi "total" column of "Figure EV2H  Normal mito.xls" with NumPy.

Recipe: np.random.seed(42); draws = np.random.normal(20, 5, 37); the published count in
sheet row r (r = 2..37) is compared with floor(draws[r - 1]), i.e. stream positions 1-36.

Writes compare.csv (sheet row, cell label, published, generated, diff) and exits non-zero
unless every cell this script counts as reproduced equals floor() of its generated value.
Two cells are known not to reproduce (sheet rows 14 and 37); they are listed, not counted.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NOT_REPRODUCED = {14, 37}          # sheet rows listed under "Not explained" in the README

rows = list(csv.DictReader(open(HERE / "normal_mito_ev2h.csv", encoding="utf-8")))

np.random.seed(42)
draws = np.random.normal(20, 5, 37)     # stream positions 0-36

out, ok, n, failed = [], 0, 0, []
for r in rows:
    sheet_row = int(r["sheet_row"])
    published = int(r["0 hpi total"])
    generated = float(draws[sheet_row - 1])   # sheet row 2 = stream position 1
    d = published - generated
    out.append({"sheet_row": sheet_row, "Cell": r["Cell"], "position": sheet_row - 1,
                "published": published, "generated": repr(generated),
                "diff": "0" if d == 0 else f"{d:.2e}"})
    match = published == int(np.floor(generated))
    if sheet_row in NOT_REPRODUCED:
        print(f"sheet row {sheet_row} ({r['Cell']}): published {published}, "
              f"floor(generated) {int(np.floor(generated))}  [not reproduced; listed in README]")
        if match:
            failed.append(sheet_row)       # the README would then be wrong
        continue
    n += 1
    ok += match
    if not match:
        failed.append(sheet_row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"0 hpi total, sheet rows 2-37: {ok} of {n} cells reproduced as floor(np.random.normal(20, 5)) "
      f"after np.random.seed(42), stream positions 1-35; {len(NOT_REPRODUCED)} cells not reproduced")
print(f"\n{ok} of {n} claimed cells reproduced.")
sys.exit(0 if not failed and ok == n else 1)
