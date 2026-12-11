"""Locations of source data and generated figures, relative to the repository root."""

from pathlib import Path

from matplotlib.text import Text
from matplotlib.transforms import Bbox

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "data"
FIGURES_DIR = REPO_ROOT / "figures"


def data_file(figure: str, name: str) -> Path:
    """Return the path of a source-data file, e.g. data_file("Fig4", "Fig4D.csv")."""
    path = DATA_DIR / figure / name
    if not path.is_file():
        raise FileNotFoundError(f"Source data not found: {path}")
    return path


def save_panel(fig, panel: str) -> None:
    """Save a panel as figures/<panel>.svg and figures/<panel>.png, cropped to its content."""
    FIGURES_DIR.mkdir(exist_ok=True)
    # Crop to everything drawn, including labels that are wider than the plot area.
    fig.canvas.draw()   # finish the layout before measuring it
    renderer = fig.canvas.get_renderer()
    boxes = [fig.get_tightbbox(renderer)]
    for text in fig.findobj(Text):
        if text.get_visible() and text.get_text().strip():
            boxes.append(text.get_window_extent(renderer).transformed(fig.dpi_scale_trans.inverted()))
    crop = Bbox.union(boxes).padded(0.03)
    for suffix in (".svg", ".png"):
        fig.savefig(FIGURES_DIR / f"{panel}{suffix}", dpi=300, facecolor="white", bbox_inches=crop)
    print(f"saved figures/{panel}.svg and figures/{panel}.png")


def save_table(table, name: str) -> None:
    """Save a results table as figures/<name>.csv."""
    FIGURES_DIR.mkdir(exist_ok=True)
    table.to_csv(FIGURES_DIR / f"{name}.csv", index=False)
    print(f"saved figures/{name}.csv")
