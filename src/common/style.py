"""Plot style and small helpers shared by all figure notebooks."""

import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager
from scipy.stats import tukey_hsd

FONT_SIZE = 8          # pt, all text
LINE_WIDTH = 0.8       # pt, axis box and ticks
TICK_LENGTH = 2.4      # pt
TICK_PAD = 2           # pt, gap between tick and tick label
COUNT_COLOR = "0.4"    # grey of the "n" row under the x axis


def apply_style() -> None:
    """Set the font and SVG options used for every panel.

    Text stays editable in the SVG files. Arial is used when it is installed;
    otherwise matplotlib's default font is used.
    """
    for candidate in ("/System/Library/Fonts/Supplemental/Arial.ttf",
                      "C:/Windows/Fonts/arial.ttf"):
        if Path(candidate).is_file():
            font_manager.fontManager.addfont(candidate)
    if "Arial" in {font.name for font in font_manager.fontManager.ttflist}:
        plt.rcParams["font.family"] = "Arial"
    plt.rcParams.update({"font.size": FONT_SIZE, "svg.fonttype": "none"})
    # In narrow panels a few dots of a swarm overlap; seaborn's note about it is not needed.
    warnings.filterwarnings("ignore", message=".*points cannot be placed.*")


def new_axes(width: float, height: float):
    """Create a figure holding one plot area of exactly width x height inches.

    The figure is larger than the plot area so that labels fit; panels are
    cropped to their content when saved.
    """
    fig = plt.figure(figsize=(width + 1.2, height + 1.4), dpi=300)
    ax = fig.add_axes([0.6 / (width + 1.2), 0.9 / (height + 1.4),
                       width / (width + 1.2), height / (height + 1.4)])
    ax.tick_params(axis="both", pad=TICK_PAD)
    return fig, ax


def change_bar_width(ax, new_width: float) -> None:
    """Set the width of every bar of a bar plot, keeping the bars centred."""
    for patch in ax.patches:
        difference = patch.get_width() - new_width
        patch.set_width(new_width)
        patch.set_x(patch.get_x() + difference * 0.5)


def style_axes(ax) -> None:
    """Draw the full axis box and the ticks at the standard weight."""
    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_linewidth(LINE_WIDTH)
        spine.set_color("black")
    ax.tick_params(axis="both", which="major", width=LINE_WIDTH, length=TICK_LENGTH,
                   labelsize=FONT_SIZE, colors="black")
    ax.tick_params(axis="both", which="minor", width=LINE_WIDTH, length=TICK_LENGTH / 2)
    # Dots and error bars that reach the axis box are drawn in full.
    for artist in [*ax.lines, *ax.collections, *ax.patches]:
        artist.set_clip_on(False)


def label_groups(ax, labels, counts=None, rotation: float = 45) -> None:
    """Label the groups on the x axis, with an optional grey row of replicate numbers.

    counts, when given, is written as "n:" followed by one number per group,
    between the axis and the group labels.
    """
    ax.set_xticks(range(len(labels)))
    ax.set_xlabel(None)
    gap = TICK_LENGTH + TICK_PAD
    if counts is not None:
        for position, count in enumerate(counts):
            ax.annotate(str(count), xy=(position, 0), xycoords=("data", "axes fraction"),
                        xytext=(0, -gap), textcoords="offset points",
                        ha="center", va="top", color=COUNT_COLOR)
        ax.annotate("n:", xy=(0, 0), xycoords="axes fraction", xytext=(-gap, -gap),
                    textcoords="offset points", ha="right", va="top", color=COUNT_COLOR)
        ax.tick_params(axis="x", pad=TICK_PAD + FONT_SIZE + 1.5)  # labels below the n row
    if rotation:
        ax.set_xticklabels(labels, rotation=rotation, ha="right", rotation_mode="anchor")
    else:
        ax.set_xticklabels(labels)


def significance_stars(p_value: float, max_stars: int = 3) -> str:
    """Return *, **, *** (and **** if max_stars=4) for p < 0.05, 0.01, 0.001 (0.0001); else 'ns'."""
    thresholds = (0.05, 0.01, 0.001, 0.0001)[:max_stars]
    return "*" * sum(p_value < threshold for threshold in thresholds) or "ns"


def tukey_table(data: pd.DataFrame, value: str, group: str, order: list) -> pd.DataFrame:
    """Tukey's HSD test between every pair of groups; one row per pair.

    With two groups this is the same as an unpaired Student's t-test.
    """
    samples = [data.loc[data[group] == name, value].to_numpy() for name in order]
    result = tukey_hsd(*samples)
    rows = []
    for i in range(len(order)):
        for j in range(i + 1, len(order)):
            rows.append({"group 1": order[i], "group 2": order[j],
                         "n 1": len(samples[i]), "n 2": len(samples[j]),
                         "mean difference": samples[j].mean() - samples[i].mean(),
                         "p (Tukey HSD)": result.pvalue[i, j],
                         "significance": significance_stars(result.pvalue[i, j])})
    return pd.DataFrame(rows)
