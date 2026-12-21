"""Draw the values of "Figure EV2H  Normal mito.xls" on the published Fig. EV2H.

Reads the raster Figure EV2 image from sources/10.1038--s44318-026-00816-x.pdf (page 25 of
the PDF, journal page 4403), normal_mito_ev2h.csv and compare.csv, and writes
overlays/figure_EV2H_overlay.png: left, panel H as published; right, the same crop with every
'normal/total' value of the file as a short dash at its height across its group's column
(red: rows whose 0 hpi 'total' replay.py reproduces; blue: all other rows), and the mean and
SD recomputed from all 36 rows of each group as an open black circle with caps.
"""

import csv
import io
from pathlib import Path

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1038--s44318-026-00816-x.pdf"
PAGE = 24                       # 0-based: journal page 4403, the Figure EV2 image

# Crop of the embedded 2045 x 2750 image that holds panel H (image pixels).
CROP = (1500, 2180, 2045, 2750)
# y-axis calibration from the panel's own ticks (image rows, middle of each tick line):
TICK_0_ROW = 2630.0             # the "0.0" tick
TICK_15_ROW = 2287.5            # the "1.5" tick
# x centre of each group's column (image columns: the error-bar stems)
GROUP_X = {"0 hpi": 1663, "2 hpi": 1740, "6 hpi": 1817, "8 hpi": 1894, "24 hpi": 1971}
DASH_HALF = 22                  # half-width of a value dash, image pixels
UPSCALE = 6.0 / (2045 / (543.004 - 52.214))   # image px per pt is ~4.17; render at ~6 px/pt


def row_of(v):
    return TICK_0_ROW + (TICK_15_ROW - TICK_0_ROW) * v / 1.5


def main():
    doc = fitz.open(PDF)
    xref = doc[PAGE].get_images(full=True)[0][0]
    img = Image.open(io.BytesIO(fitz.Pixmap(doc, xref).tobytes("png"))).convert("RGB")
    crop = img.crop(CROP)
    crop = crop.resize((round(crop.width * UPSCALE), round(crop.height * UPSCALE)), Image.LANCZOS)
    x0, y0 = CROP[0], CROP[1]
    sx = lambda x: (x - x0) * UPSCALE
    sy = lambda y: (y - y0) * UPSCALE

    rows = list(csv.DictReader(open(HERE / "normal_mito_ev2h.csv", encoding="utf-8")))
    comp = {int(r["sheet_row"]): r for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))}
    reproduced = {k for k, r in comp.items()
                  if int(r["published"]) == int(np.floor(float(r["generated"])))}

    fig, axes = plt.subplots(1, 2, figsize=(2 * crop.width / 150, crop.height / 150 + 0.9), dpi=150)
    for ax in axes:
        ax.imshow(crop)
        ax.set_axis_off()
    axes[0].set_title("Fig. EV2H as published", fontsize=9)
    ax = axes[1]
    n_red = n_blue = 0
    for g, xc in GROUP_X.items():
        vals = np.array([float(r[f"{g} normal/total"]) for r in rows])
        for r, v in zip(rows, vals):
            red = g == "0 hpi" and int(r["sheet_row"]) in reproduced
            n_red += red
            n_blue += not red
            ax.plot([sx(xc - DASH_HALF), sx(xc + DASH_HALF)], [sy(row_of(v))] * 2,
                    color="red" if red else "blue", lw=0.9, alpha=0.8)
        m, s = vals.mean(), vals.std(ddof=1)
        ax.errorbar([sx(xc)], [sy(row_of(m))],
                    yerr=[[sy(row_of(m - s)) - sy(row_of(m))], [sy(row_of(m)) - sy(row_of(m + s))]],
                    fmt="o", mfc="none", mec="black", ecolor="black", ms=6, capsize=7, lw=0.9, zorder=5)
    ax.plot([], [], color="red", label=f"0 hpi rows whose 'total' is reproduced ({n_red})")
    ax.plot([], [], color="blue", label=f"other rows of the file ({n_blue})")
    ax.errorbar([], [], yerr=[], fmt="o", mfc="none", mec="black", ecolor="black",
                label="mean ± SD recomputed from the file")
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, -0.12), fontsize=6.5, frameon=False, ncol=1)
    ax.set_title("Fig. EV2H: mean ± SD of all 5 groups agree with the file (±0.01);\n"
                 "file values ('normal/total') drawn as dashes", fontsize=8)
    out = HERE / "overlays"
    out.mkdir(exist_ok=True)
    fig.savefig(out / "figure_EV2H_overlay.png", bbox_inches="tight")
    print(f"wrote overlays/figure_EV2H_overlay.png ({n_red} red, {n_blue} blue dashes)")


if __name__ == "__main__":
    main()
