# Reproducing data in "Disruption of ER-mitochondria contact sites by coronavirus replication organelles sustains viral replication via NSP3 stabilization" with a random number generator

**Summary**

- 34 of the 36 per-cell "total" mitochondria counts in the 0 hpi group of the source-data file `Figure EV2H  Normal mito.xls` (Sheet1, cells C2:C37) equal `floor(np.random.normal(20, 5))` after `np.random.seed(42)` in NumPy, stream positions 1-35 in order.
- The Figure EV2 legend presents these as counts "from TEM images" of SARS-CoV-2-infected Vero E6 cells, "pooling data from the three replicates". The paper does not say any values were simulated or generated.
- The file is the data plotted in Fig. EV2H: the mean ± SD of all five groups in the published panel agree with the file's `normal/total` column to within ±0.01, and Dunnett's test on the file's 36 rows per group gives p = 0.7462 (2 hpi) and p = 0.2323 (6 hpi), within 0.0001 of the printed 0.7463 and 0.2322.
- Two 0 hpi totals do not reproduce: sheet row 14 (11; the draw gives 10) and the last row, 37 (16; the next draw gives 21). The 24 hpi totals repeat with a period of six rows.

## Paper

Xinyue Zheng, Liqiao Hu, Xubing Long, Zhilei Zhao, Rongrong Chen, Rong Bai, Buyun Tian, Maoge Zhou, Binbin Ding, Tao Xu, Zonghong Li. "Disruption of ER-mitochondria contact sites by coronavirus replication organelles sustains viral replication via NSP3 stabilization". *The EMBO Journal* 45(13), 4379-4416 (2026). DOI: [10.1038/s44318-026-00816-x](https://doi.org/10.1038/s44318-026-00816-x). Europe PMC: [PMC13323368](https://europepmc.org/article/PMC/PMC13323368).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article ([doi.org/10.1038/s44318-026-00816-x](https://doi.org/10.1038/s44318-026-00816-x)) and download "Figure EV2 Source Data" (`44318_2026_816_MOESM12_ESM.zip`, also linked from Europe PMC, [PMC13323368](https://europepmc.org/article/PMC/PMC13323368), under Supplementary materials). In the zip, open `H/Figure EV2H  Normal mito.xls`, Sheet1. The 0 hpi group is columns A-E; the matched values are column C (`total`), cells C2:C37 (cells labelled C1-C36 in column B). `normal_mito_ev2h.csv` in this repository is a transcription of the whole sheet (all five groups, rows 2-37), so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/The-EMBO-Journal-2026-PMC13323368-10.1038--s44318-026-00816-x-mitochondria-counts.git
   cd The-EMBO-Journal-2026-PMC13323368-10.1038--s44318-026-00816-x-mitochondria-counts
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`, `np.random.normal`), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   sheet row 14 (C13): published 11, floor(generated) 10  [not reproduced; listed in README]
   sheet row 37 (C36): published 16, floor(generated) 21  [not reproduced; listed in README]
   0 hpi total, sheet rows 2-37: 34 of 34 cells reproduced as floor(np.random.normal(20, 5)) after np.random.seed(42), stream positions 1-35; 2 cells not reproduced

   34 of 34 claimed cells reproduced.
   ```
   Success is the last line `34 of 34 claimed cells reproduced.` and exit status 0. It writes `compare.csv` with the published value, the exact generated value and their difference for all 36 cells of the column.
5. **Check it by hand, without this repository's code.** Paste into a Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   draws = np.random.normal(20, 5, 37)
   print(np.floor(draws[1:6]).astype(int))
   ```
   It prints `[19 23 27 18 18]`. These equal the published cells C2 = 19, C3 = 23, C4 = 27, C5 = 18 and C6 = 18 (cells labelled C1-C5) of the 0 hpi `total` column.

## Dataset

`Figure EV2H  Normal mito.xls` has one sheet with five blocks side by side, one per time point (0, 2, 6, 8 and 24 hpi). Each block has the columns `Cell` (C1-C36), `total`, `normal` and `normal/total`, one row per cell. What the paper says:

- Figure EV2 legend, panel E: "Representative TEM images of mitochondrial morphology and DMV formation in SARS-CoV-2-infected Vero E6 cells (MOI = 2; hpi = 0, 2, 6, 8, 24)."
- Figure EV2 legend, panel H: "Quantification of the proportion of normal mitochondria relative to total mitochondria from TEM images in (E). This analysis was performed using three independent experimental replicates. A total of >35 cells were counted per group, pooling data from the three replicates. Data are presented as mean ± SD; P values were calculated by one-way ANOVA. Source data are available online for this figure."
- Results: "Notably, mitochondrial structural damage was observed starting from 8 hpi in both infection models, coinciding with progressive DMV accumulation over the subsequent hours (Fig. EV2A,B,D–F,H )."
- Methods, Statistical analysis: "All quantitative data are presented as the mean ± SD from at least 3 independent experiments. Significance was assessed using unpaired two-tailed Student’ s t tests or analysis of variance (ANOVA) with GraphPad Prism (version 8)".
- Data availability: "This study includes no data deposited in external repositories. The source data of this paper are collected in the following database record: biostudies:S-SCDT-10_1038-S44318-026-00816-x."

The legends, Methods and data statement do not mention simulation, random numbers or a seed.

## Finding

```python
import numpy as np

np.random.seed(42)
draws = np.random.normal(20, 5, 36)     # stream positions 0-35, mean 20, SD 5

# Fig. EV2H, 0 hpi, column "total": sheet rows 2-36 (cells labelled C1-C35)
total_0hpi = []
for position in range(1, 36):           # position 0 is not used
    total_0hpi.append(int(np.floor(draws[position])))

print(total_0hpi)
```

- **Distribution.** Normal with mean 20 and SD 5, cut to an integer with `floor()` (for these positive values the same as `int()`). The 35 draws give counts from 10 to 29.
- **Stream positions.** Sheet row *r* holds position *r* − 1: rows 2-36 are positions 1-35, consecutive and in order. Position 0 (22.48, floor 22) is not in the column.
- **Exceptions.** Row 14 (C13) reads 11 where the draw gives 10.43 (floor 10); row 37 (C36) reads 16 where position 36 gives 21.04. So 34 of the 36 cells reproduce.
- **Derived columns.** `normal/total` is `normal` divided by `total` in all 180 rows (check 1), so the 34 reproduced totals enter the plotted ratio as denominators. The `normal` column itself was not reproduced (see "Not explained").
- The paper does not say these values were simulated.

"How to reproduce" shows how to run and check it.

## Published vs generated values

Built from `compare.csv`: the first five rows, rows 13-16 around the first exception, and the last three rows; all 36 rows are in `compare.csv`. `generated` is rounded to 3 decimals here and exact in `compare.csv`. `*` marks the two cells that do not reproduce.

| sheet row | Cell | stream position | published total | generated | floor(generated) |
|---|---|---|---|---|---|
| 2 | C1 | 1 | 19 | 19.309 | 19 |
| 3 | C2 | 2 | 23 | 23.238 | 23 |
| 4 | C3 | 3 | 27 | 27.615 | 27 |
| 5 | C4 | 4 | 18 | 18.829 | 18 |
| 6 | C5 | 5 | 18 | 18.829 | 18 |
| rows 7-12 | | | | | |
| 13 | C12 | 12 | 21 | 21.210 | 21 |
| 14 | C13 | 13 | 11 | 10.434 | 10 * |
| 15 | C14 | 14 | 11 | 11.375 | 11 |
| 16 | C15 | 15 | 17 | 17.189 | 17 |
| rows 17-34 | | | | | |
| 35 | C34 | 34 | 24 | 24.113 | 24 |
| 36 | C35 | 35 | 13 | 13.896 | 13 |
| 37 | C36 | 36 | 16 | 21.044 | 21 * |

## Figure EV2 compared with the source data

Fig. EV2H is a raster dot plot of `normal/total` per cell with mean ± SD bars (article page 4403). The y axis is calibrated from its own 0.0 and 1.5 ticks; one image pixel is 0.0044 units, and bar positions are read to ±0.01. From `figure_comparison.csv`:

| group | file n | file mean ± SD | published mean (read) | published mean − SD, mean + SD (read) | largest difference | agrees (±0.01) |
|---|---|---|---|---|---|---|
| 0 hpi | 36 | 0.8908 ± 0.0954 | 0.891 | 0.795, 0.985 | 0.0012 | yes |
| 2 hpi | 36 | 0.8710 ± 0.0627 | 0.870 | 0.808, 0.933 | 0.0010 | yes |
| 6 hpi | 36 | 0.8539 ± 0.0705 | 0.854 | 0.782, 0.922 | 0.0024 | yes |
| 8 hpi | 36 | 0.2908 ± 0.1105 | 0.289 | 0.180, 0.399 | 0.0023 | yes |
| 24 hpi | 36 | 0.2503 ± 0.0945 | 0.250 | 0.155, 0.342 | 0.0028 | yes |

- **Fig. EV2H plots the file's values.** All five groups' mean and both SD caps agree with the file's `normal/total` column within ±0.01 (largest difference 0.0028). The file's values span the published dots in every group, including the lowest 0 hpi dots (13/21 = 0.619 and 15/23 = 0.652) and the 8 hpi dot at 0.667.
- **The printed p-values come from all 36 rows.** Dunnett's comparisons with 0 hpi (the multiple-comparison test Prism offers after a one-way ANOVA) give 2 hpi p = 0.7462 and 6 hpi p = 0.2323 from scipy (printed 0.7463 and 0.2322; scipy integrates the Dunnett distribution numerically), and p below 0.0001 for 8 and 24 hpi (check 3). Without the two 0 hpi rows that do not reproduce, the same test gives 0.8121 and 0.2876 (check 4).

## Figure overlays

Left: Fig. EV2H as published. Right: the same crop with each `normal/total` value of the file as a short dash across its group's column (red: the 34 rows whose 0 hpi `total` replay.py reproduces; blue: all other rows), and the mean ± SD recomputed from the file as an open black circle with caps.

![Fig. EV2H: published, and with the source data values drawn on top](overlays/figure_EV2H_overlay.png)

Fig. EV2H of Zheng et al. 2026 (CC BY 4.0), with the source data values drawn on top.

## Supporting observations (`python checks.py`)

1. `normal/total` equals `normal / total` in 180 of 180 rows.
2. Fig. EV2H's mean ± SD bars agree with the file in 5 of 5 groups (table above).
3. Dunnett's test on all 36 rows per group gives p-values for 2 and 6 hpi within 0.0001 of the printed ones and p < 0.0001 for 8 and 24 hpi; one-way ANOVA F = 500.6.
4. Leaving out the two 0 hpi rows that do not reproduce changes those p-values to 0.8121 and 0.2876.
5. The 0 hpi totals range from 11 to 29 (mean 18.44, SD 4.67). Sheet rows 14 and 15 (C13 and C14) are identical: total 11, normal 10, ratio 0.9091.
6. In the 0 hpi group `normal` equals `total` in 8 of 36 cells; `normal` never exceeds `total` in any group.
7. The 24 hpi totals repeat with a period of six rows: 22 of 30 cells equal the cell six rows above, and the six blocks read `20 18 22 19 21 23 | 17 20 22 19 21 24 | 18 20 22 19 21 23 | 18 20 22 19 21 24 | 18 20 22 19 21 23 | 18 20 22 19 21 24`. Their SD is 1.92, against 4.67 to 6.38 in the other groups, where 0 to 3 of 30 cells equal the cell six rows above.

## Not explained

- **Sheet row 14 (C13), 0 hpi total = 11.** The stream gives 10.434, floor 10. Row 15 (C14) also reads 11 (position 14 gives 11.375), and rows 14 and 15 are identical in all three columns (check 5).
- **Sheet row 37 (C36), 0 hpi total = 16.** Position 36 gives 21.044. The value 16 does not follow from the next draw.
- **Position 0** (22.48) is not in the column; the column starts at position 1.
- **The `normal` columns** of all five groups, the `total` columns of 2, 6, 8 and 24 hpi, and the differences `total` − `normal`, were screened with `rngdetect` 0.6.1 on the CPU, one file per group (`screen/ev2h_*.csv`, results in `screen/out_ev2h_*/`) against its main index (34,246 streams over 1,105 seeds: NumPy, Python, R, MATLAB and Stata generators). None matched. The same run finds the 0 hpi `total` match (NumPy seed 42, offset 1, 34 values), so the pass detects this kind of column.
- **The 24 hpi totals** repeat in blocks of six (check 7). No generator explains them.

## Open checks

- Figure EV2D (MHV-infected 17Cl-1 cells) has the same layout in `D/Figure EV2D Normal mito.xls` of the same zip. Its `total`, `normal` and `total` − `normal` columns for all five time points were screened the same way (`screen/ev2d_*.csv`, `screen/out_ev2d_*/`) with no match; its figure was not compared, and the other Figure EV2 files (C, G) were not rescreened here.
- No preprint or thesis version of this work was looked for beyond the article.
- The original TEM image sets for the 0 hpi group would show whether the counts were taken from images.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `np.random.normal(20, 5, n)` in the legacy `RandomState` equals `20 + 5 * np.random.standard_normal(n)` bit for bit; the standard normals come in pairs from the polar method, and position 0 is the first of the first pair (the screen's `numpy_legacy:normal:even` stream with seed 42).
- `floor()` was identified from the cells: `round()` would give 28 for C4 (27.615), which reads 27.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 44318_2026_816_MOESM12_ESM.zip, H/Figure EV2H  Normal mito.xls | `np.random.seed(42)`, then `np.random.normal(20, 5, 36)` | — | 1–35 | 34 of 34 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this file |
| `normal_mito_ev2h.csv` | Sheet1 of `Figure EV2H  Normal mito.xls`, transcribed: sheet row, cell label, and `total`, `normal`, `normal/total` for each of the five groups |
| `replay.py` | regenerates the 0 hpi `total` column with NumPy and compares all 36 cells; writes `compare.csv` |
| `compare.csv` | sheet row, cell label, stream position, published, generated (exact), diff |
| `checks.py` | checks without the generator: ratio column, Fig. EV2H mean ± SD, Dunnett p-values, repeated 24 hpi pattern; writes `figure_comparison.csv` |
| `figure_comparison.csv` | Fig. EV2H: recomputed and published (read) mean ± SD per group |
| `make_overlays.py` | draws the file's values on Fig. EV2H from the article PDF (in `sources/`, not committed) |
| `overlays/figure_EV2H_overlay.png` | the overlay |
| `screen/` | `rngdetect screen` inputs (one CSV per group of Fig. EV2H and Fig. EV2D: total, normal, total − normal) and outputs (`out_*/`) |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py   # needs the article PDF in sources/
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by the National Natural Science Foundation of China [92469107 to Zonghong Li], the R&D Program of Guangzhou Laboratory [GZNL2024A01008 to Binbin Ding and ZL-SRPG2200205 to Zonghong Li] and Guangdong Province High-level Talent Youth Project [2021QN02Y939 to Zonghong Li]."
