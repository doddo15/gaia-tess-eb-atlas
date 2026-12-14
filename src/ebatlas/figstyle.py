"""Plain journal-style figures: one panel per file, no titles, short labels.

    from ebatlas.figstyle import new_figure, save, INK, ACCENT, MUTED
    fig, ax = new_figure()
    ax.plot(...)
    save(fig, "atlas/tebc/triples/figures/p1_p2")      # writes .png and .pdf

Single-column size (3.4 x 3.0 in), STIX fonts to match the text of an AAS/A&A paper, ticks inside
on all four sides with minor ticks, no frame on legends. Colours: indigo for the main sample, one
accent colour for the subset that matters, violet/darkviolet for context.
"""
from __future__ import annotations

from pathlib import Path

# testing new plot colours
INK = "black"
ACCENT = "dodgerblue"      
ACCENT2 = "firebrick"
MUTED = "grey"
LIGHT = "silver"

# alternative color scheme
# INK = "saddlebrown"
# ACCENT = "firebrick"
# ACCENT2 = "maroon"
# MUTED = "sienna"
# LIGHT = "peru"

RC = {
    "font.family": "STIXGeneral",
    "mathtext.fontset": "stix",
    "font.size": 10,
    "axes.labelsize": 10,
    "legend.fontsize": 8,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.linewidth": 0.8,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.top": True,
    "ytick.right": True,
    "xtick.minor.visible": True,
    "ytick.minor.visible": True,
    "xtick.major.size": 4,
    "ytick.major.size": 4,
    "xtick.minor.size": 2,
    "ytick.minor.size": 2,
    "legend.frameon": False,
    "legend.handletextpad": 0.3,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.03,
}


def new_figure(width=3.4, height=3.0):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update(RC)
    fig, ax = plt.subplots(figsize=(width, height))
    return fig, ax


def save(fig, stem, pdf=True):
    """Write <stem>.png (and <stem>.pdf). Returns the png path."""
    import matplotlib.pyplot as plt
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(stem.with_suffix(".png"))
    if pdf:
        fig.savefig(stem.with_suffix(".pdf"))
    plt.close(fig)
    return stem.with_suffix(".png")


def binomial_err(k, n):
    """Simple 1-sigma binomial error on k/n (Wilson-like floor for k = 0)."""
    import numpy as np
    k, n = np.asarray(k, float), np.asarray(n, float)
    p = np.where(n > 0, k / np.maximum(n, 1), np.nan)
    return np.sqrt(np.maximum(p * (1 - p), 1.0 / np.maximum(n, 1)) / np.maximum(n, 1))
