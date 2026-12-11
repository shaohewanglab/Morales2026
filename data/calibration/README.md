# Single-dye controls for two-colour pulse-chase

`single_dye_controls.csv` holds line-scan ROIs from glands or organ explants labelled
with only one HaloTag ligand (AF488 or JF549i). They give the bleed-through between the
two channels (alpha, beta) and the relative brightness of the two dyes (gamma); see
`src/common/pulse_chase.py`.

| `control_set` | Controls | Used for |
|---|---|---|
| `salivary_gland` | salivary glands from three imaging sessions (6 glands per dye), bud/cleft/neck/duct ROIs | Fig 2C, 2I, 3B, 3C |
| `organs` | one lung and one kidney explant per dye, bud/duct ROIs | Fig 2E (lung), 2G (kidney) |

All ROIs of a set are pooled into one calibration. The three salivary-gland sessions were
imaged with the same settings as the experiments (two-photon excitation at 980 nm, 15 % laser
power, detector gain 50) and give alpha = 0.107, beta = 0.030, gamma = 0.634.

Gamma compares the brightness of different glands (AF488-only against JF549i-only), so it is
less precise than alpha and beta: single sessions give 0.54 to 0.86. It scales every absolute
turnover rate of a panel by the same amount and has little effect on comparisons between the
groups of a panel.

Columns: `pulse_AF488_density` and `chase_JF549i_density` are the background-subtracted
intensity per pixel of line length in the AF488 and JF549i channels. See `data/README.md`.
