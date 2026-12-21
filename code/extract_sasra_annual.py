"""Read the key tables of the SASRA SACCO Supervision Annual Report 2025 into a small CSV of derived values.

Usage (PowerShell, from the project root):
    python code\\extract_sasra_annual.py --pdf pdfs\\SSR-2025-Final-06_10_2026.pdf

Reads only the pages that hold Table 13 (p.50), Table 5 (p.34), Table 14 (p.58), Table 15 (p.62) and the note on
how the statistics were compiled (p.174), using pdfplumber. Writes data-sample/inputs/sasra_annual_values.csv with
the value as printed and the PDF page. The PDF itself is not copied into the project.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NUM = r"-?[\d,]+\.?\d*"
ROW5 = re.compile(r"(DT-SACCOs|NWDT-SACCOs|Totals)\s+(%s)\s+(%s)\s+(%s)\s+(-?[\d.]+)%%\s+(-?[\d.]+)%%" % (NUM, NUM, NUM))
MEASURES13 = ["Total assets", "Gross loans and advances", "Allowance for loan loss", "Net loans and advances",
              "Total deposits", "Capital reserves (including retained earnings)", "Retained earnings"]


def page_lines(pdf, n):
    return (pdf.pages[n - 1].extract_text() or "").split("\n")


def extract(pdf_path):
    import pdfplumber
    rows = []
    with pdfplumber.open(pdf_path) as pdf:
        # Table 13, page 50: 7 measures x (DT, NWDT, Totals), columns 2023, 2024, 2025 and two growth rates
        found = [m.groups() for l in page_lines(pdf, 50) for m in [ROW5.search(l)] if m]
        if len(found) != 21:
            raise SystemExit("Table 13: expected 21 rows on page 50, found %d" % len(found))
        for i, (seg, a, b, c, g1, g2) in enumerate(found):
            measure = MEASURES13[i // 3]
            for per, v in (("Dec 2023", a), ("Dec 2024", b), ("Dec 2025", c)):
                rows.append(("Table 13", 50, "%s %s" % (measure, seg), per, v, "KSh bn"))
            rows.append(("Table 13", 50, "%s %s growth" % (measure, seg), "2023/24", g1 + "%", "%"))
            rows.append(("Table 13", 50, "%s %s growth" % (measure, seg), "2024/25", g2 + "%", "%"))
        # Table 5, page 34: nominal GDP and the SACCO industry's total assets
        for l in page_lines(pdf, 34):
            m = re.match(r"Nominal GDP \(Billions\)\s+(%s)\s+(%s)\s+(%s)\s+(%s)" % ((NUM,) * 4), l)
            if m:
                for y, v in zip((2022, 2023, 2024, 2025), m.groups()):
                    rows.append(("Table 5", 34, "Nominal GDP (KSh bn)", "Dec %d" % y, v, "KSh bn"))
            m = re.match(r"Regulated SACCOs\s+(%s)\s+([\d.]+)%%\s+(%s)\s+([\d.]+)%%\s+(%s)\s+([\d.]+)%%\s+(%s)\s+([\d.]+)%%" % ((NUM,) * 4), l)
            if m:
                g = m.groups()
                for y, v in zip((2022, 2023, 2024, 2025), g[0::2]):
                    rows.append(("Table 5", 34, "Regulated SACCOs total assets", "Dec %d" % y, v, "KSh bn"))
        # Table 14, page 58: grand totals
        for l in page_lines(pdf, 58):
            m = re.match(r"Grand Totals\s+(\d+)\s+(\d+)\s+(\d+)\s+(%s)\s+(%s)\s+(%s)" % ((NUM,) * 3), l)
            if m:
                for y, v in zip((2023, 2024, 2025), m.groups()[3:]):
                    rows.append(("Table 14", 58, "Grand totals, total assets", "Dec %d" % y, v, "KSh bn"))
        # Table 15, page 62: segment totals and grand totals
        seg = []
        for l in page_lines(pdf, 62):
            m = re.match(r"(Total|GRAND TOTALS)\s+(\d+)\s+(\d+)\s+(\d+)\s+(%s)\s+(%s)\s+(%s)" % ((NUM,) * 3), l)
            if m:
                if m.group(1) == "Total":
                    seg.append(m.groups()[4:7])
                else:
                    for y, v in zip((2023, 2024, 2025), m.groups()[4:7]):
                        rows.append(("Table 15", 62, "Grand totals, total assets", "Dec %d" % y, v, "KSh bn"))
        for k, vals in enumerate(seg, 1):
            for y, v in zip((2023, 2024, 2025), vals):
                rows.append(("Table 15", 62, "Segment %d total assets" % k, "Dec %d" % y, v, "KSh bn"))
        # page 174: basis of the statistics
        txt = " ".join(page_lines(pdf, 174))
        m = re.search(r"based on the Regulated SACCOs.{0,10}Audited Financial Statements for the period ended December 2025 which had been approved by the Authority as at 30th April, 2026", txt)
        rows.append(("Note on page 174", 174, "Statistics are based on audited financial statements approved by 30 April 2026",
                     "Dec 2025", "found" if m else "NOT FOUND", ""))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--out", default=str(ROOT / "data-sample" / "inputs" / "sasra_annual_values.csv"))
    args = ap.parse_args()
    rows = extract(args.pdf)
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["table", "page", "item", "period", "value_as_printed", "unit"])
        w.writerows(rows)
    print("rows written:", len(rows), "->", args.out)


if __name__ == "__main__":
    main()
