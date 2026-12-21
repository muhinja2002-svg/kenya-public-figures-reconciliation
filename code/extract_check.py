"""Check register values against the real PDFs. RAWLINGS STEP: not run in the build environment,
because the Treasury and CBK PDFs could not be downloaded there.

Usage (PowerShell, from the project root, after downloading the two PDFs into .\\pdfs):
    python code\\extract_check.py --s01 pdfs\\treasury-qebr-h1-fy2025-26.pdf --s02 pdfs\\cbk-annual-report-2025-26.pdf

What it does for every register value from S01 or S02 whose method is paragraph or table_text:
  1. extracts the text of every PDF page with pdfplumber;
  2. looks for the value, written the way the page prints it (with thousands commas, or 1 or 2 decimals), on each page;
  3. writes outputs/extraction_check.csv with the pages where it was found and a verdict.

It tests that the typed value appears in the document's text layer. It does not replace the
30-value page-by-page check in outputs/verification_sample.csv. Values in image tables
(Treasury Tables 4 to 9 and 13) cannot be found this way and are reported as 'not in text layer'.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon  # noqa: E402


def candidate_strings(value, precision, raw):
    """Ways a page might print this value."""
    out = set()
    decimals = 0
    if precision < 1:
        decimals = len(("%.6f" % precision).rstrip("0").split(".")[1])
    out.add(("{:,.%df}" % decimals).format(value))
    out.add(("{:.%df}" % decimals).format(value))
    # Treasury Table 10 is in KSh million: also try the unconverted figure
    if abs(value) >= 1 and precision == 0.001:
        out.add("{:,.0f}".format(value * 1000))
    # parenthesis negatives
    if value < 0:
        out.add(("{:,.%df}" % decimals).format(abs(value)))
    return {s for s in out if s}


def find_pages(pages, needles):
    hits = []
    for i, text in enumerate(pages, 1):
        for n in needles:
            if re.search(r"(?<![\d.,])" + re.escape(n) + r"(?![\d])", text):
                hits.append(i)
                break
    return hits


def check_observations(obs, page_texts):
    """obs: list of observation dicts; page_texts: {source_id: [page text, ...]}"""
    results = []
    for o in obs:
        if o["source_id"] not in page_texts or o["method"] not in ("paragraph", "table_text"):
            continue
        needles = candidate_strings(o["value"], o["precision"], o["raw_as_published"])
        hits = find_pages(page_texts[o["source_id"]], needles)
        verdict = "found in text layer" if hits else "not in text layer"
        results.append({"obs_id": o["obs_id"], "source_id": o["source_id"], "location": o["location"],
                        "value": o["value"], "pdf_pages_found": ";".join(map(str, hits)), "verdict": verdict})
    return results


def read_pdf(path):
    import pdfplumber
    with pdfplumber.open(path) as pdf:
        return [(p.extract_text() or "") for p in pdf.pages]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--s01", required=True, help="Treasury QEBR PDF")
    ap.add_argument("--s02", required=True, help="CBK Annual Report PDF")
    args = ap.parse_args()
    page_texts = {"S01": read_pdf(args.s01), "S02": read_pdf(args.s02)}
    obs = recon.observations(recon.load_comparisons())
    res = check_observations(obs, page_texts)
    out = recon.OUT / "extraction_check.csv"
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(res[0].keys()))
        w.writeheader()
        w.writerows(res)
    found = sum(r["verdict"] == "found in text layer" for r in res)
    print("checked %d values; found in text layer: %d; not found: %d" % (len(res), found, len(res) - found))
    print("written:", out)


if __name__ == "__main__":
    main()
