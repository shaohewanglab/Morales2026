# Source data: column dictionary

One table per plotted panel; `index.csv` lists the panel, notebook and table. Embryonic
stages are those used in the paper. Intensities are in camera or detector counts.

## Columns shared by the line-scan tables

Fig 2C, 2E, 2G, 2I, 3B, 3C and `calibration/single_dye_controls.csv` hold one row per
line-scan ROI: a line traced along the basement membrane in one optical section.

| Column | Meaning |
|---|---|
| `experiment` | experiment identifier (date-based) |
| `gland`, `explant` | the gland or organ explant the ROI belongs to; the replicate unit |
| `roi` | ROI number within the gland or explant |
| `z_index` | optical section of the z-stack in which the line was traced (first section = 0) |
| `line_length_px` | length of the traced line, in pixels |
| `pulse_AF488_density` | AF488 (pulse) signal of the ROI: background-subtracted intensity summed over a 6-pixel-wide band along the line, divided by the line length |
| `chase_JF549i_density` | the same for JF549i (chase) |
| `chase_hours` | time between pulse and fixation, in hours (Fig 2C, 2E, 2G, 2I; 2 h for Fig 3B and 3C) |
| `region` | part of the organ: bud, cleft, neck or duct |
| `stage` | embryonic stage at dissection (Fig 2I) |
| `treatment` | DMSO, BLEB (blebbistatin), BB-94, or BLEB + BB-94 |

## `calibration/single_dye_controls.csv`

Explants labelled with one dye only. See `calibration/README.md`.

| Column | Meaning |
|---|---|
| `control_set` | `salivary_gland` or `organs` |
| `session` | imaging date of the controls (YYMMDD) |
| `dye` | `AF488 only` or `JF549i only` |
| `tissue` | salivary gland, lung or kidney |
| `sample` | control gland or explant |

## `Fig1/Fig1H.csv`

One row per adult tissue section.

| Column | Meaning |
|---|---|
| `organ`, `animal`, `section` | organ, mouse identifier, section identifier |
| `turnover_pct_per_week` | collagen IV turnover rate of the section, % per week |
| `dye_brightness_ratio_gamma` | brightness factor used to bring the two dyes to the same scale |
| `initial_pulse_fraction_f0` | fraction of sites labelled by the pulse at the start of the chase, from the pulse-saturation control |
| `tissue_fraction_measured` | fraction of the basement-membrane pixels of the section that entered the measurement |
| `excluded`, `exclusion_reason` | sections left out of the animal means, and why |

## `Fig3/Fig3E-F.csv`

One row per traced bud.

| Column | Meaning |
|---|---|
| `field`, `image` | imaged field of the gland and its image |
| `bud` | bud number within the image |
| `z_plane` | optical section in which the bud was traced |
| `pixel_size_um` | pixel size, µm |
| `bm_length_um` | length of basement membrane traced on the bud, µm |
| `n_breaches`, `breach_length_um` | number and summed length of gaps of 10 µm or more in the collagen IV signal |
| `background_counts` | background intensity used for the image |

## `Fig4/Fig4D.csv`

One row per gel lane.

| Column | Meaning |
|---|---|
| `experiment` | explant experiment the lysate came from |
| `gel_image` | scan of the gel |
| `lane_set` | the four treatments run side by side; the pairing unit of the test |
| `upper_band`, `lower_band` | background-subtracted AF488 signal of the full-length band and of the cleaved band |
| `pct_cleaved` | 100 × lower / (lower + upper) |
| `box_width_px`, `box_height_px` | size of the measurement box placed on each band |
| `background_above_per_px`, `background_below_per_px` | background per pixel measured above and below the bands |
| `warnings` | notes written by the measurement script when boxes touched: `bg_below touches the lower box` (the background box sat directly against the band box) and `upper/lower boxes overlap by 1 rows`. Empty when there was none. Flagged and unflagged lanes give the same values within about 3 % cleaved |

## `Fig4/Fig4H.csv`

One row per line-scan ROI, followed at 0, 4 and 8 h after blebbistatin washout.

| Column | Meaning |
|---|---|
| `group` | A, cleavage blocked before washout (BB-94); B, cleavage allowed (DMSO) |
| `chamber` | culture chamber of the imaging dish |
| `embryo` | embryo the gland came from |
| `gland`, `position` | gland (replicate unit) and imaging position within it |
| `signal_density_0h`, `_4h`, `_8h` | pulse signal of the ROI at each time: (summed intensity in the band − background median × band area) / line length |
| `line_length_px_0h`, `_4h`, `_8h` | length of the traced line at each time, pixels |
| `background_median_0h`, `_4h`, `_8h` | background median used at each time |

## `FigS1/FigS1E.csv`

One row per mouse.

| Column | Meaning |
|---|---|
| `ear_tag` | mouse identifier |
| `genotype`, `strain`, `zygosity`, `sex` | as named |
| `date_of_birth`, `date_measured` | dates; all mice were weighed at 8 weeks |
| `weight_g` | body weight, g |

## `FigS4/FigS4C.csv`, `FigS4/FigS4F.csv`

One row per line-scan ROI.

| Column | Meaning |
|---|---|
| `sample` | pulse duration, or single-dye reference (`AF488 only`, `JF549i only`) |
| `gland`, `roi`, `z_index`, `line_length_px` | as in the line-scan tables |
| `pulse_AF488_mean`, `chase_JF549i_mean` | mean background-subtracted intensity of each channel in the ROI band |

## `FigS5/FigS5B.csv`

One row per cross-section of the bud basement membrane.

| Column | Meaning |
|---|---|
| `hours_in_BB94` | time in BB-94 before fixation |
| `gland` | gland (replicate unit); each time point is a separate set of glands |
| `image`, `bud`, `z_index` | image, bud within it, and optical section |
| `position_along_bm_um` | position of the cross-section along the traced basement membrane, µm |
| `integrated_intensity` | JF549i signal above background, summed across the basement membrane (counts × µm) |
