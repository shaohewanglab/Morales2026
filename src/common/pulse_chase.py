"""Two-colour pulse-chase calculations for basement-membrane line-scan ROIs.

Glands are labelled first with one HaloTag ligand (pulse, AF488: collagen present
at the start) and later with a second one (chase, JF549i: collagen added since).
Each ROI is a line traced along the basement membrane; its signal density is the
background-subtracted intensity per pixel of line length, in each channel.

Calibration uses glands labelled with a single dye:
    alpha  bleed-through of AF488 into the chase channel
    beta   bleed-through of JF549i into the pulse channel
    gamma  brightness of AF488 relative to JF549i for the same amount of protein
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd

from common.paths import data_file


@dataclass
class Calibration:
    alpha: float
    beta: float
    gamma: float


def load_calibration(control_set: str, tissue: str = None) -> Calibration:
    """Compute alpha, beta and gamma from single-dye control ROIs.

    control_set is "salivary_gland" or "organs" (see data/calibration/README.md).
    All control ROIs of the set (every region and imaging session) are pooled.
    For the organ controls, tissue selects the organ ("lung" or "kidney").
    """
    controls = pd.read_csv(data_file("calibration", "single_dye_controls.csv"))
    controls = controls[controls["control_set"] == control_set]
    if tissue is not None:
        controls = controls[controls["tissue"] == tissue]
    if controls.empty:
        raise ValueError(f"No control ROIs for control_set={control_set!r}, tissue={tissue!r}")
    green = controls[(controls["dye"] == "AF488 only") & (controls["pulse_AF488_density"] > 0)]
    red = controls[(controls["dye"] == "JF549i only") & (controls["chase_JF549i_density"] > 0)]
    return Calibration(
        alpha=float((green["chase_JF549i_density"] / green["pulse_AF488_density"]).mean()),
        beta=float((red["pulse_AF488_density"] / red["chase_JF549i_density"]).mean()),
        gamma=float(green["pulse_AF488_density"].mean() / red["chase_JF549i_density"].mean()),
    )


def old_and_new_collagen(rois: pd.DataFrame, calibration: Calibration) -> pd.DataFrame:
    """Add 'old' and 'new' collagen signal to each ROI, in the same units.

    old = pulse signal, bleed-through removed, scaled to the chase dye's brightness
    new = chase signal, bleed-through removed
    Negative values after bleed-through removal are set to zero.
    """
    pulse, chase = rois["pulse_AF488_density"], rois["chase_JF549i_density"]
    rois = rois.copy()
    rois["old"] = (pulse - calibration.beta * chase).clip(lower=0) / calibration.gamma
    rois["new"] = (chase - calibration.alpha * pulse).clip(lower=0)
    return rois


def turnover_rate(rois: pd.DataFrame, chase_hours: float) -> pd.Series:
    """First-order turnover rate of each ROI, in % per hour.

    f = old / (old + new) is the fraction of collagen that is still old after the
    chase. With first-order replacement f = exp(-k t), so k = -ln(f) / t.
    """
    old_fraction = (rois["old"] / (rois["old"] + rois["new"])).clip(1e-9, 1 - 1e-9)
    return 100 * -np.log(old_fraction) / chase_hours
