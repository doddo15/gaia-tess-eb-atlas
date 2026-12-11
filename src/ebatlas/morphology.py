"""Light-curve morphology classes, and what each class may be used for.

TEBC (Prsa et al. 2022) gives `morph_coeff`, the morphology parameter of Matijevic et al. (2012): a
continuous value in [0, 1], 0 for the widest detached systems, 1 for ellipsoidal variables (and
`morph_dist`, the distance from the morphology manifold, in the database but not the CSV export).
The class boundaries below are the ones used for the Kepler EB catalog (Matijevic et al. 2012):
detached < 0.5, semi-detached 0.5-0.7, overcontact 0.7-0.8, ellipsoidal > 0.8. They are
approximate (the parameter is continuous); `MORPH_EDGES` keeps them in one place.

Without a coefficient (the M&M catalog, or TEBC's -1 sentinel), `morph_class` falls back on the
eclipse widths in phase: a primary wider than 0.25 of the orbit is overcontact-like, narrower than
0.12 detached-like; in between stays unknown. Semi-detached systems cannot be told from widths.

What the classes change downstream (USE lists the analyses each class takes part in):
  detached      everything: masses, eccentricities and circularization, apsidal motion, timings
  semidetached  no circularization (mass transfer keeps them circular at any period); timings get a
                quadratic term (mass transfer changes the period steadily); masses kept but flagged
  overcontact   no eccentricity work (the secondary sits at 0.5 by geometry); no mass-precision
                headline (blended, rotationally broadened lines bias K); timings averaged over each
                primary-secondary pair (starspots shift them in opposite directions)
  ellipsoidal   the inner orbit need not be edge-on (it may not eclipse): out of the alignment and
                mutual-inclination work, and M sin^3 i is not ~M
  unknown       treated like detached, flagged
"""
from __future__ import annotations

import numpy as np

MORPH_EDGES = (("detached", 0.5), ("semidetached", 0.7), ("overcontact", 0.8), ("ellipsoidal", 1.01))
CLASSES = ("detached", "semidetached", "overcontact", "ellipsoidal", "unknown")
USE = {
    "circularization": ("detached", "unknown"),
    "ecosw": ("detached", "semidetached", "unknown"),
    "masses": ("detached", "semidetached", "unknown"),
    "alignment": ("detached", "semidetached", "overcontact", "unknown"),
    "timing_mean_pairs": ("overcontact",),
    "timing_quadratic": ("semidetached",),
}


def morph_class(coeff, primary_width=np.nan):
    """(class, source) for one EB: from the coefficient if there is one, else from the primary width."""
    c = float(coeff) if coeff is not None and np.isfinite(coeff) and coeff >= 0 else np.nan
    if np.isfinite(c):
        for name, hi in MORPH_EDGES:
            if c < hi:
                return name, "coefficient"
        return "ellipsoidal", "coefficient"
    w = float(primary_width) if primary_width is not None and np.isfinite(primary_width) else np.nan
    if np.isfinite(w):
        if w > 0.25:
            return "overcontact", "widths"
        if w < 0.12:
            return "detached", "widths"
    return "unknown", "none"


def classify_table(t):
    """Arrays (morph_class, morph_source) for a table with morph_coeff and/or primary_width columns."""
    n = len(t)
    coeff = np.asarray(t["morph_coeff"], float) if "morph_coeff" in t.colnames else np.full(n, np.nan)
    w = np.asarray(t["primary_width"], float) if "primary_width" in t.colnames else np.full(n, np.nan)
    out = [morph_class(c, x) for c, x in zip(coeff, w)]
    return np.array([o[0] for o in out]), np.array([o[1] for o in out])


def lookup(catalog):
    """{eb_id: (morph_coeff, morph_class, morph_source)} from a loaded catalog table."""
    cls, src = classify_table(catalog)
    coeff = np.asarray(catalog["morph_coeff"], float) if "morph_coeff" in catalog.colnames else np.full(len(catalog), np.nan)
    return {str(e): (float(c), k, s) for e, c, k, s in zip(catalog["eb_id"], coeff, cls, src)}


def attach(t, lut):
    """Add morph_coeff, morph_class and morph_source columns to table t (keyed on eb_id)."""
    ids = np.asarray(t["eb_id"]).astype(str)
    get = lambda e: lut.get(e, (np.nan, "unknown", "none"))
    t["morph_coeff"] = [get(e)[0] for e in ids]
    t["morph_class"] = [get(e)[1] for e in ids]
    t["morph_source"] = [get(e)[2] for e in ids]
    return t


def allowed(classes, analysis):
    """Boolean mask: which rows may enter `analysis` (a key of USE)."""
    return np.isin(np.asarray(classes).astype(str), USE[analysis])
