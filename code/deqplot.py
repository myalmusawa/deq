"""Small helpers that let every figure script draw its figure as the book shows it.

The book draws its figures with TikZ from the CSV files that the figure scripts
write. When you run a figure script yourself (on your computer or from the QR
code in Colab), its last block draws the same figure with Matplotlib: the same
panels, curves, points, ranges and labels. The labels are in English because
Matplotlib does not join Arabic letters; the title gives the figure's number.
Change a parameter at the top of the script, run it again, and look.

    fig, ax = figure("2.1.7", 2, 2)     # a titled figure with 2 x 2 panels
    d = read(DATA / "match_1.csv")      # the columns of a CSV file, by name
    field(ax[0, 0], DATA / "match_1.csv")   # a direction field (x, y, u, v)
    show(fig)

The book's build sets DEQ_NO_PREVIEW=1, so show() closes the figure without
displaying it. With DEQ_PREVIEW_SAVE=<folder> it saves it there as figure-<number>.png.
"""
import os

import numpy as np

__all__ = ["read", "figure", "field", "middle", "left", "show", "np",
           "INK", "TEAL", "ORANGE", "GREEN", "BLUE", "GRAY", "COFFEE", "TANK", "EPID", "FISH", "CAR"]

# the book's colours
INK, TEAL, ORANGE, GREEN, BLUE, GRAY = "#222222", "#1F6F78", "#D9531E", "#4E8A5F", "#1C7ED6", "0.55"
COFFEE, TANK, EPID, FISH, CAR = "#8A5A2B", "#1C7ED6", "#B3261E", "#2E8B57", "#6A4C93"


def read(path):
    """The columns of a CSV file as a dict of NumPy arrays (lines starting with # are skipped).

    A column that holds text keeps it as strings."""
    with open(path, encoding="utf-8") as fh:
        lines = [l.rstrip("\n") for l in fh if l.strip() and not l.startswith("#")]
    names = [c.strip() for c in lines[0].split(",")]
    rows = [l.split(",") for l in lines[1:]]
    cols = {}
    for j, n in enumerate(names):
        vals = [r[j].strip() if j < len(r) else "" for r in rows]
        try:
            cols[n] = np.array([float(v) if v else np.nan for v in vals])
        except ValueError:
            cols[n] = np.array(vals)
    return cols


def figure(number, nrows=1, ncols=1, size=None, **kw):
    """A figure titled "Figure <number>" with nrows x ncols panels.

    ax is one Axes for one panel, a list of them for one row or column, a grid otherwise."""
    import matplotlib.pyplot as plt

    size = size or (4.6 * ncols, 3.6 * nrows)
    fig, ax = plt.subplots(nrows, ncols, figsize=size, **kw)
    fig.suptitle(f"Figure {number}", fontsize=11)
    fig.deq_number = number
    return fig, ax


def field(ax, path, color=GRAY, lw=0.8):
    """Draw a direction field from a CSV whose first four columns are x, y, u, v:
    a short segment from (x, y) to (x + u, y + v) at each point."""
    from matplotlib.collections import LineCollection

    x, y, u, v = list(read(path).values())[:4]
    seg = np.stack([np.c_[x, y], np.c_[x + u, y + v]], axis=1)
    ax.add_collection(LineCollection(seg, colors=color, linewidths=lw))


def middle(ax):
    """Axes that cross at the origin, as in the book's figures of x and y."""
    for side in ("left", "bottom"):
        ax.spines[side].set_position("zero")
    ax.spines[["top", "right"]].set_visible(False)


def left(ax, grid=False):
    """Axes on the left and the bottom only (the book's graphs against time), with an optional grid."""
    ax.spines[["top", "right"]].set_visible(False)
    if grid:
        ax.grid(True, color="0.88", lw=0.6)
        ax.set_axisbelow(True)


def show(fig):
    """Show the figure (save it with DEQ_PREVIEW_SAVE, or just close it during the book's build)."""
    import matplotlib.pyplot as plt

    fig.tight_layout()
    if os.environ.get("DEQ_PREVIEW_SAVE"):
        name = f"figure-{getattr(fig, 'deq_number', 'x')}.png"
        fig.savefig(os.path.join(os.environ["DEQ_PREVIEW_SAVE"], name), dpi=90)
        plt.close(fig)
    elif os.environ.get("DEQ_NO_PREVIEW"):
        plt.close(fig)
    else:
        plt.show()
