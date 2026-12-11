# Morales et al. 2026 — analysis code and source data

Code and source data to regenerate the plotted panels of

> Morales EA, Wu D, Mohar B, Zhu J, Lavis LD, Wang S. Actomyosin extracts cleaved collagen IV
> to preserve basement membrane integrity during branching morphogenesis. 2026.

Every plotted panel has one source-data table in `data/` and is made by a notebook in
`notebooks/`. Raw microscopy data are not in this repository (see *Data availability*).

## Requirements

Python 3.11 or later.

```
pip install -r requirements.txt
```

## View or regenerate the panels

The notebooks are saved with their outputs, so every plot and statistics table can be read
directly on GitHub without running anything.

To regenerate everything:

```
python make_all_figures.py
```

This runs each notebook from top to bottom. Panels are written to `figures/` as
`<panel>.svg` and `<panel>.png`, with the statistics as `<panel>_stats.csv`. A single
notebook can also be opened in Jupyter and run on its own.

Every notebook has the same structure: load the source data, calibrate (pulse-chase
panels), compute the plotted values, plot, statistics.

## Panel, notebook and source data

| Panel | Plotted quantity | One dot is | Statistics | Notebook | Source data |
|---|---|---|---|---|---|
| Fig 1H | Collagen IV turnover rate in adult organs (%/week) | animal | none | `Fig1H_adult_organ_turnover` | `data/Fig1/Fig1H.csv` |
| Fig 2C | BM turnover rate, E13 salivary gland regions (%/h) | gland | Tukey HSD | `Fig2C_salivary_gland_regions` | `data/Fig2/Fig2C.csv` |
| Fig 2E | BM turnover rate, E13 lung bud and duct (%/h) | explant | Tukey HSD | `Fig2E-G_lung_kidney` | `data/Fig2/Fig2E.csv` |
| Fig 2G | BM turnover rate, E13 kidney bud and duct (%/h) | explant | Tukey HSD | `Fig2E-G_lung_kidney` | `data/Fig2/Fig2G.csv` |
| Fig 2I | Bud BM turnover rate, E12 to E15 (%/h) | gland | Tukey HSD | `Fig2I_developmental_stages` | `data/Fig2/Fig2I.csv` |
| Fig 3B | Bud BM turnover rate under BLEB and BB-94 (%/h) | gland | Tukey HSD | `Fig3B_turnover_treatments` | `data/Fig3/Fig3B.csv` |
| Fig 3C | Old and new COL4A2, fold change over DMSO | gland | Tukey HSD on log2 fold change | `Fig3C_old_new_collagen` | `data/Fig3/Fig3C.csv` |
| Fig 3E | BM length breached (%) | gland | none | `Fig3E-F_basement_membrane_breaches` | `data/Fig3/Fig3E-F.csv` |
| Fig 3F | Buds with at least one breach (%) | gland | none | `Fig3E-F_basement_membrane_breaches` | `data/Fig3/Fig3E-F.csv` |
| Fig 4D | COL4A2-HaloTag cleaved (%) | lane set | paired t-test vs DMSO, Holm | `Fig4D_percent_cleaved` | `data/Fig4/Fig4D.csv` |
| Fig 4H | Pulse signal remaining after blebbistatin washout | gland | none | `Fig4H_sequential_washout` | `data/Fig4/Fig4H.csv` |
| Fig S1E | Body weight, wild type and Col4a2-HT (g) | mouse | Student's t-test | `FigS1E_body_weight` | `data/FigS1/FigS1E.csv` |
| Fig S4C | HaloTag saturation after AF488 pulse (%) | ROI | none | `FigS4C-F_pulse_saturation` | `data/FigS4/FigS4C.csv` |
| Fig S4F | HaloTag saturation after AF488 pulse, with BB-94 (%) | ROI | none | `FigS4C-F_pulse_saturation` | `data/FigS4/FigS4F.csv` |
| Fig S5B | Collagen IV intensity at the bud BM during BB-94 treatment (fold of 0 h) | gland | Tukey HSD vs 0 h | `FigS5B_BB94_time_course` | `data/FigS5/FigS5B.csv` |

The two-colour pulse-chase panels (Fig 2C, 2E, 2G, 2I, 3B, 3C) also read
`data/calibration/single_dye_controls.csv`; see `data/calibration/README.md`.
The same table is in `data/index.csv`. Every column of every source-data table is explained
in `data/README.md`.

Significance marks in the published figures follow the statistics tables printed in the
notebooks (`*` p < 0.05, `**` p < 0.01, `***` p < 0.001, `****` p < 0.0001); they were placed on the panels
during figure assembly and are not drawn by the notebooks. For the two-group comparisons in
Fig 2E and 2G, Tukey's HSD test is the same as an unpaired Student's t-test.

Image panels, schematics, blots and gels have no source-data table.

## Embryonic stages

Stages in the notebooks and source data are those used in the paper. The names of the raw
image files and folders use the staging of the animal facility, which is one day later:
a file named E14 holds what the paper calls E13.

## Layout

```
data/                 source data, one table per plotted panel (columns: data/README.md)
  calibration/        single-dye controls shared by the pulse-chase panels
notebooks/            the notebooks that make the plotted panels
src/
  common/             shared code: plot style, file paths, pulse-chase calculation
figures/              generated panels (not committed)
make_all_figures.py   runs every notebook
```

## How the turnover rate is calculated

Tissue is labelled first with one HaloTag ligand (pulse: collagen present at that time)
and later with a second one (chase: collagen added since). After removing bleed-through
and scaling the two dyes to the same brightness, the fraction of collagen that is still
old is `f = old / (old + new)`. With first-order replacement `f = f_pulse(0) · exp(-k t)`,
where `f_pulse(0)` is the fraction labelled by the pulse at the start of the chase, so the
turnover rate is `k = -ln(f / f_pulse(0)) / t`, reported in % per hour (embryonic organs) or
% per week (adult organs).

In this repository `f_pulse(0)` is 1 for the embryonic explants (the calculation is in
`src/common/pulse_chase.py`). For the adult organs it is the value measured in the
pulse-saturation control, given for every section in `data/Fig1/Fig1H.csv`.

## Data availability

Source data for all plotted panels are provided here and with the article. The tables in
`data/` were measured from the raw images with FIJI and Python; that image-analysis code is
not part of this repository. Raw image data: [repository and accession, to be added on
publication].

## Citation

[Morales et al., 2026. Citation to be finalized on publication.]

## License

Code is licensed under the MIT License (`LICENSE`). The source data in `data/` are licensed
under CC BY 4.0 (`LICENSE-data`).
