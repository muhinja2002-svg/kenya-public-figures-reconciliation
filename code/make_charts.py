"""Draw the two charts from the register. Run from the project root: python code/make_charts.py"""
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import MaxNLocator  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon  # noqa: E402

rows = recon.load_comparisons()
OUT = recon.OUT

# Chart 1: how the 70 comparisons classify
order = ["match", "rounding", "revision", "definition", "timing", "unexplained"]
colors = {"match": "#4C9F70", "rounding": "#9BC9AE", "revision": "#3B6EA5", "definition": "#8E6CB0",
          "timing": "#C9A227", "unexplained": "#B5483A"}
counts = Counter(r["category"] for r in rows)
fig, ax = plt.subplots(figsize=(8, 4.2))
vals = [counts.get(c, 0) for c in order]
bars = ax.barh(order[::-1], vals[::-1], color=[colors[c] for c in order[::-1]])
for b, v in zip(bars, vals[::-1]):
    ax.text(v + 0.4, b.get_y() + b.get_height() / 2, str(v), va="center", fontsize=10)
ax.set_xlabel("Number of side-by-side comparisons (n = %d)" % len(rows))
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.set_title("Treasury, CBK, KNBS and SASRA figures: how 70 comparisons classify", fontsize=11, loc="left")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.01, "Source: outputs/comparisons.csv (hand-transcribed from the sources in data-sample/sources.csv). "
         "'unexplained' = no cause stated in the documents opened.", fontsize=7, color="#555555")
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(OUT / "chart_categories.png", dpi=160)
plt.close(fig)

# Chart 2: Q3 2025 sector growth, Treasury review (Feb 2026) vs CBK annual report (2026)
sect = [r for r in rows if r["figure_id"] == "F07"]
sect.sort(key=lambda r: r["val_b"] - r["val_a"])
labels = [r["item"].replace("Agriculture, forestry and fishing", "Agriculture, forestry, fishing") for r in sect]
a = [r["val_a"] for r in sect]
b = [r["val_b"] for r in sect]
y = range(len(sect))
fig, ax = plt.subplots(figsize=(8.5, 5.4))
h = 0.38
ax.barh([i + h / 2 for i in y], a, height=h, color="#3B6EA5", label="National Treasury review (Feb 2026)")
ax.barh([i - h / 2 for i in y], b, height=h, color="#E08A3C", label="CBK annual report 2025/26 (Table 3.1)")
for i, (va, vb) in enumerate(zip(a, b)):
    ax.text(va + 0.25, i + h / 2, "%.1f" % va, va="center", fontsize=8)
    ax.text(vb + 0.25, i - h / 2, "%.1f" % vb, va="center", fontsize=8)
ax.set_yticks(list(y))
ax.set_yticklabels(labels, fontsize=9)
ax.set_xlabel("Real GDP growth, third quarter 2025, % year on year")
ax.set_title("Same quarter, two vintages: Q3 2025 sector growth in two reports", fontsize=11, loc="left")
ax.legend(frameon=False, fontsize=9, loc="lower right")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.01, "Both cite KNBS. Treasury values from S01 pp.1-3; CBK values from S02 Table 3.1 p.8. "
         "Cause of each gap: see outputs/exceptions.csv (revision where documented).", fontsize=7, color="#555555")
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(OUT / "chart_q3_sector_growth.png", dpi=160)
plt.close(fig)
print("charts written")
