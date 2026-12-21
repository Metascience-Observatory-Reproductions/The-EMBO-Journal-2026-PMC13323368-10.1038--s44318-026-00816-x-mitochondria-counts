"""Consistency checks on "Figure EV2H  Normal mito.xls" that need no generator.

Reads normal_mito_ev2h.csv (the sheet, transcribed) and writes figure_comparison.csv.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "normal_mito_ev2h.csv", encoding="utf-8")))
GROUPS = ["0 hpi", "2 hpi", "6 hpi", "8 hpi", "24 hpi"]
total = {g: np.array([int(r[f"{g} total"]) for r in rows]) for g in GROUPS}
normal = {g: np.array([int(r[f"{g} normal"]) for r in rows]) for g in GROUPS}
ratio = {g: np.array([float(r[f"{g} normal/total"]) for r in rows]) for g in GROUPS}

# Panel H as published (raster figure, page 4403 of the article PDF). Values read off the
# image by make_overlays.py's calibration (tick 0.0 at image row 2630, tick 1.5 at row
# 2287.5; 1 pixel = 0.0044 units): the y of the lower SD cap, the mean line and the upper
# SD cap of each group, measured as the middle of each black line.
PUBLISHED_BARS = {           # group: (mean - SD, mean, mean + SD)
    "0 hpi": (0.795, 0.891, 0.985),
    "2 hpi": (0.808, 0.870, 0.933),
    "6 hpi": (0.782, 0.854, 0.922),
    "8 hpi": (0.180, 0.289, 0.399),
    "24 hpi": (0.155, 0.250, 0.342),
}
READ_TOLERANCE = 0.01
PRINTED_P = {"2 hpi": "p = 0.7463", "6 hpi": "p = 0.2322", "8 hpi": "p < 0.0001", "24 hpi": "p < 0.0001"}

k = 0
def obs(text):
    global k
    k += 1
    print(f"{k}. {text}")

# 1. ratio column
bad = sum(int(not np.isclose(ratio[g][i], normal[g][i] / total[g][i], rtol=0, atol=1e-15))
          for g in GROUPS for i in range(len(rows)))
obs(f"'normal/total' equals normal / total in {5 * len(rows) - bad} of {5 * len(rows)} rows "
    f"({len(rows)} cells per group, sheet rows 2-37).")

# 2. summary statistics and the figure
fig_rows = []
for g in GROUPS:
    m, s = ratio[g].mean(), ratio[g].std(ddof=1)
    lo, pm, hi = PUBLISHED_BARS[g]
    diffs = [lo - (m - s), pm - m, hi - (m + s)]
    agree = all(abs(d) <= READ_TOLERANCE for d in diffs)
    fig_rows.append({"panel": "EV2H", "group": g, "file_n": len(ratio[g]),
                     "file_mean": f"{m:.4f}", "file_sd": f"{s:.4f}",
                     "published_mean_read": pm, "published_sd_low_read": lo, "published_sd_high_read": hi,
                     "max_abs_diff": f"{max(abs(d) for d in diffs):.4f}", "tolerance": READ_TOLERANCE,
                     "agrees": "yes" if agree else "no"})
with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(fig_rows[0]))
    w.writeheader()
    w.writerows(fig_rows)
n_agree = sum(r["agrees"] == "yes" for r in fig_rows)
obs(f"Fig. EV2H: {n_agree} of 5 groups have mean and both SD caps within ±{READ_TOLERANCE} of the "
    "mean ± SD of 'normal/total' recomputed from all 36 rows of the file: "
    + "; ".join(f"{r['group']} {r['file_mean']} ± {r['file_sd']} (largest difference {r['max_abs_diff']})"
                for r in fig_rows) + ".")

# 3. Dunnett's test, as GraphPad Prism's one-way ANOVA with comparisons to the control
d = stats.dunnett(*[ratio[g] for g in GROUPS[1:]], control=ratio["0 hpi"], random_state=1)
obs("Dunnett's multiple comparisons against 0 hpi on 'normal/total', all 36 rows per group: "
    + "; ".join(f"{g} p = {p:.5f} (printed '{PRINTED_P[g]}')" for g, p in zip(GROUPS[1:], d.pvalue))
    + f". One-way ANOVA F = {stats.f_oneway(*ratio.values()).statistic:.1f}.")
keep = [i for i in range(len(rows)) if i not in (12, 35)]
d_sub = stats.dunnett(*[ratio[g] for g in GROUPS[1:]], control=ratio["0 hpi"][keep], random_state=1)
obs("Leaving out the two 0 hpi rows whose totals do not reproduce (sheet rows 14 and 37), the same "
    f"test gives 2 hpi p = {d_sub.pvalue[0]:.4f} and 6 hpi p = {d_sub.pvalue[1]:.4f}; the printed "
    "0.7463 and 0.2322 correspond to all 36 rows.")

# 4. 0 hpi totals
t0 = total["0 hpi"]
obs(f"0 hpi 'total': {len(t0)} cells, range {t0.min()}-{t0.max()}, mean {t0.mean():.2f}, SD {t0.std(ddof=1):.2f}. "
    f"Sheet rows 14 and 15 (C13, C14) both read total {t0[12]}, normal {normal['0 hpi'][12]}, "
    f"normal/total {ratio['0 hpi'][12]:.4f}.")

# 5. normal against total
abn = total["0 hpi"] - normal["0 hpi"]
obs(f"0 hpi: 'normal' equals 'total' in {int((abn == 0).sum())} of 36 cells. 'normal' exceeds 'total' in "
    f"{int(sum((normal[g] > total[g]).sum() for g in GROUPS))} of 180 cells.")

# 6. the 24 hpi totals repeat with period 6
t24 = total["24 hpi"]
same = int((t24[6:] == t24[:-6]).sum())
blocks = [" ".join(str(v) for v in t24[i:i + 6]) for i in range(0, 36, 6)]
obs(f"24 hpi 'total' repeats with a period of 6 rows: {same} of 30 cells equal the cell 6 rows above. "
    f"The six blocks of six are: {' | '.join(blocks)}. Range {t24.min()}-{t24.max()}, SD {t24.std(ddof=1):.2f} "
    f"(other groups: " + ", ".join(f"{g} {total[g].std(ddof=1):.2f}" for g in GROUPS[:4]) + ").")
for g in GROUPS[:4]:
    s = int((total[g][6:] == total[g][:-6]).sum())
    print(f"   {g}: {s} of 30 cells equal the cell 6 rows above.")
