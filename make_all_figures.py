"""Regenerate every plotted panel of the paper from the source data in data/.

Runs each notebook in notebooks/ from top to bottom and saves it with its
outputs. The notebooks write the panels to figures/ as SVG and PNG, together
with the statistics tables.

Run:  python make_all_figures.py
"""

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent


def main():
    notebooks = sorted((REPO_ROOT / "notebooks").glob("Fig*.ipynb"))
    failed = []
    for notebook in notebooks:
        result = subprocess.run(
            [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook",
             "--execute", "--inplace", notebook.name],
            cwd=notebook.parent, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"ok      {notebook.name}")
        else:
            print(f"FAILED  {notebook.name}\n{result.stderr}")
            failed.append(notebook.name)
    print(f"\n{len(notebooks) - len(failed)} of {len(notebooks)} notebooks ran; panels are in figures/")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
