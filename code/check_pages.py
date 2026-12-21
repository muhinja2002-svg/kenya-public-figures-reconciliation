"""Check each register value against the page the register cites, in the real PDF (page level, not whole document).

Usage (PowerShell, from the project root):
    python code\\check_pages.py --source S02 --pdf pdfs\\cbk-annual-report-2025-26.pdf

The register cites PRINTED page numbers. The script reads the printed number from each PDF page's footer line
('8 CENTRAL BANK OF KENYA' or 'CENTRAL BANK OF KENYA 9'), builds a printed-page to PDF-page map, and looks for the
value, written the way the page prints it, on the cited page. Output: data-sample/validation/page_check_<source>.csv (a validation record, kept with the inputs).
Chart labels and values typed from a different page than the one cited show up as 'not on cited page'.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extract_check  # noqa: E402
import recon  # noqa: E402

FOOT = [re.compile(r"^(\d{1,3})\s+CENTRAL BANK OF KENYA\s*$", re.I), re.compile(r"^CENTRAL BANK OF KENYA\s+(\d{1,3})\s*$", re.I),
        re.compile(r"^([ivxlc]{1,6})\s+CENTRAL BANK OF KENYA\s*$", re.I), re.compile(r"^CENTRAL BANK OF KENYA\s+([ivxlc]{1,6})\s*$", re.I)]


def page_texts(pdf_path):
    import pdfplumber
    with pdfplumber.open(pdf_path) as pdf:
        return [(p.extract_text() or "") for p in pdf.pages]


def printed_map(texts):
    """printed page label -> PDF page index. Footers that could not be read are filled in from the dominant offset."""
    out = {}
    for i, t in enumerate(texts, 1):
        lines = [re.sub(r"\s+", " ", l).strip() for l in t.split("\n") if l.strip()]
        for l in lines[-4:]:
            for pat in FOOT:
                m = pat.match(l)
                if m:
                    out.setdefault(m.group(1).lower(), i)
    from collections import Counter
    offs = Counter(i - int(k) for k, i in out.items() if k.isdigit())
    if offs:
        off, n = offs.most_common(1)[0]
        if n >= 0.8 * sum(offs.values()):
            for n_ in range(1, len(texts) - off + 1):
                out.setdefault(str(n_), n_ + off)
    return out


def cited_pages(loc):
    return re.findall(r"\bp\.\s*([ivxlc]+|\d+)", loc, flags=re.I)


def check(source, pdf_path):
    texts = page_texts(pdf_path)
    pmap = printed_map(texts)
    rows = []
    for o in recon.observations(recon.load_comparisons()):
        if o["source_id"] != source or o["method"] not in ("paragraph", "table_text", "chart_label"):
            continue
        pages = cited_pages(o["location"])
        needles = extract_check.candidate_strings(o["value"], o["precision"], o["raw_as_published"])
        found_on = None
        for pg in pages:
            idx = pmap.get(pg.lower())
            if idx and extract_check.find_pages([texts[idx - 1]], needles):
                found_on = pg
                break
        anywhere = bool(extract_check.find_pages(texts, needles))
        rows.append({"obs_id": o["obs_id"], "location": o["location"], "value": o["value"], "cited_pages": ";".join(pages),
                     "pdf_pages_mapped": ";".join(str(pmap.get(p.lower(), "?")) for p in pages),
                     "verdict": "found on cited page" if found_on else ("on another page only" if anywhere else "not found"),
                     "found_on_printed_page": found_on or ""})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True)
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    rows = check(a.source, a.pdf)
    out = Path(a.out) if a.out else recon.DATA / "validation" / ("page_check_%s.csv" % a.source)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    from collections import Counter
    print(Counter(r["verdict"] for r in rows), "->", out)


if __name__ == "__main__":
    main()
