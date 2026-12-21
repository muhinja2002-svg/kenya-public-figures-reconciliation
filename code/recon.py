"""Core logic for the s1-local reconciliation.

Rules (written down so a reviewer can challenge them):
1. diff = value_a - value_b, both already in the same unit (see pairs.csv).
2. tolerance = half of the coarser published unit: max(prec_a, prec_b) / 2.
   A difference inside the tolerance could come from rounding the same
   underlying number to two precisions, so it is called 'rounding'.
   A difference of exactly zero is a 'match'.
3. Anything larger is an exception. An exception takes its category from
   data-sample/classification.csv, where each row records the evidence.
   An exception with no row there is 'unclassified' and the tests fail.
4. Allowed categories: definition, timing, revision, rounding, unexplained.
   'unexplained' is used whenever the documents opened do not state a cause.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data-sample"
OUT = ROOT / "outputs"

CATEGORIES = {"match", "rounding", "definition", "timing", "revision", "unexplained"}
EPS = 1e-9


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def family(publisher):
    """Group publisher labels into the five organisations plus the IMF and one news outlet."""
    t = publisher.lower()
    if t.startswith("national treasury"):
        return "Treasury"
    if t.startswith("cbk") or t.startswith("central bank"):
        return "CBK"
    if t.startswith("knbs"):
        return "KNBS"
    if t.startswith("sasra"):
        return "SASRA"
    if t.startswith("imf"):
        return "IMF"
    return "News (The Star)"


def tolerance(prec_a, prec_b):
    return max(prec_a, prec_b) / 2.0


def classify(val_a, val_b, prec_a, prec_b, manual=None):
    """Return (category, evidence_level, basis)."""
    diff = round(val_a - val_b, 9)
    if abs(diff) < EPS:
        return "match", "documented", "Values equal."
    if abs(diff) <= tolerance(prec_a, prec_b) + EPS:
        return "rounding", "documented", "Difference within half of the coarser published unit."
    if manual:
        return manual["category"], manual["evidence_level"], manual["basis"]
    return "unclassified", "none", "No classification row."


def load_sources():
    return read_csv(DATA / "sources.csv")


def load_comparisons():
    pairs = read_csv(DATA / "pairs.csv")
    manual = {r["pair_id"]: r for r in read_csv(DATA / "classification.csv")}
    rows = []
    for p in pairs:
        va, vb = float(p["val_a"]), float(p["val_b"])
        pa, pb = float(p["prec_a"]), float(p["prec_b"])
        cat, ev, basis = classify(va, vb, pa, pb, manual.get(p["pair_id"]))
        diff = round(va - vb, 9)
        row = dict(p)
        row.update(
            val_a=va, val_b=vb, prec_a=pa, prec_b=pb,
            diff=diff,
            pct_diff=(diff / abs(vb) * 100.0) if vb != 0 else None,
            tol=tolerance(pa, pb),
            category=cat, evidence_level=ev, basis=basis,
            family_a=family(p["pub_a"]), family_b=family(p["pub_b"]),
            beyond_tolerance=abs(diff) > tolerance(pa, pb) + EPS,
        )
        rows.append(row)
    return rows


def exceptions(rows):
    """Every pair whose difference is beyond the rounding tolerance (some are explained as rounding of summed parts)."""
    return [r for r in rows if r["beyond_tolerance"]]


def observations(rows):
    """Unpivot pairs into one row per published value (the 'register')."""
    obs = []
    for r in rows:
        for side in ("a", "b"):
            obs.append({
                "obs_id": "%s-%s" % (r["pair_id"], side.upper()),
                "pair_id": r["pair_id"],
                "figure_id": r["figure_id"],
                "item": r["item"],
                "period": r["period"],
                "unit": r["unit"],
                "source_id": r["src_" + side],
                "publisher": r["pub_" + side],
                "location": r["loc_" + side],
                "raw_as_published": r["raw_" + side],
                "value": r["val_" + side],
                "precision": r["prec_" + side],
                "method": r["method_" + side],
            })
    return obs
