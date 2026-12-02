"""A quick preview of the data files that a figure script writes.

The book draws its figures with TikZ from these CSV files. When you run a
figure script yourself, the last lines call preview() so that you see a plot at
once: change the parameters at the top of the script, run it again, and look.

preview(DATA, ["a.csv", "b.csv"]) groups the files by the name of their first
column and draws each group in its own panel:
  * a file with columns x, y, u, v is a direction field (short segments);
  * a file whose first column increases is drawn as curves against it;
  * any other file is drawn as points (second column against the first).
Files that start with comment lines (#) are read correctly. Set the
environment variable DEQ_NO_PREVIEW=1 to skip the plot (the book's build does).
"""
import os
from pathlib import Path

import numpy as np


def _read(path):
    with open(path, encoding="utf-8") as fh:
        lines = [l for l in fh if l.strip() and not l.startswith("#")]
    names = [c.strip() for c in lines[0].split(",")]
    rows = []
    for l in lines[1:]:
        try:
            rows.append([float(c) if c.strip() else np.nan for c in l.split(",")])
        except ValueError:          # a row with text (labels): skip it
            continue
    if not rows:
        return names, None
    width = min(len(r) for r in rows)
    return names[:width], np.array([r[:width] for r in rows])


def _draw(ax, name, names, a):
    x = a[:, 0]
    low = [n.lower() for n in names]
    if len(names) == 4 and low[2:] in (["u", "v"], ["dx", "dy"]):
        ax.quiver(a[:, 0], a[:, 1], a[:, 2], a[:, 3], angles="xy",
                  pivot="mid", color="0.6", headwidth=0, headlength=0,
                  headaxislength=0)
        return
    pairs = (len(names) > 2 and len(names) % 2 == 0
             and len({n[0] for n in names[0::2]}) == 1
             and len({n[0] for n in names[1::2]}) == 1)
    if pairs and not low[0][0] == low[1][0]:     # x1, v1, x2, v2, ...
        for j in range(0, a.shape[1], 2):
            ax.plot(a[:, j], a[:, j + 1], lw=1.3, label=f"{name}: {names[j]}")
        return
    increasing = len(x) > 1 and np.all(np.diff(x[~np.isnan(x)]) >= 0)
    style = "-" if increasing and len(x) > 25 else "o-" if increasing else "o"
    for j in range(1, a.shape[1]):
        ax.plot(x, a[:, j], style, ms=3, lw=1.3,
                label=f"{name}: {names[j]}")


def preview(data_dir, files, title=None):
    """Plot the CSV files (names inside data_dir) written by a figure script."""
    if os.environ.get("DEQ_NO_PREVIEW"):
        return
    import matplotlib.pyplot as plt

    groups = {}
    for f in files:
        names, a = _read(Path(data_dir) / f)
        if a is not None and a.shape[1] >= 2:
            groups.setdefault(names[0], []).append((Path(f).stem, names, a))
    if not groups:
        return
    fig, axes = plt.subplots(1, len(groups), figsize=(5 * len(groups), 4),
                             squeeze=False)
    for ax, (xname, items) in zip(axes[0], groups.items()):
        for stem, names, a in items:
            _draw(ax, stem, names, a)
        ax.set_xlabel(xname)
        labelled = ax.get_legend_handles_labels()[0]
        if labelled and len(labelled) <= 8:
            ax.legend(fontsize=7)
    if title:
        fig.suptitle(title)
    fig.tight_layout()
    plt.show()
