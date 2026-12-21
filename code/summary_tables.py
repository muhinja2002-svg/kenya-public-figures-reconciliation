"""Pandas summaries of the comparisons: by category and kind, by figure, by evidence level.
Run from the project root: python code/summary_tables.py"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon  # noqa: E402

df = pd.DataFrame(recon.load_comparisons())
df["is_exception"] = ~df["category"].isin(["match", "rounding"])

by_kind = pd.crosstab(df["category"], df["kind"], margins=True, margins_name="total")
by_figure = (df.groupby(["figure_id", "figure_name"])
               .agg(comparisons=("pair_id", "count"),
                    exceptions=("is_exception", "sum"),
                    unexplained=("category", lambda s: int((s == "unexplained").sum())))
               .reset_index())
by_evidence = pd.crosstab(df.loc[df["is_exception"], "category"], df.loc[df["is_exception"], "evidence_level"],
                          margins=True, margins_name="total")

out = recon.OUT
out.mkdir(exist_ok=True)
by_kind.to_csv(out / "summary_category_by_kind.csv")
by_figure.to_csv(out / "summary_by_figure.csv", index=False)
by_evidence.to_csv(out / "summary_exceptions_by_evidence.csv")
print(by_kind, "\n")
print(by_evidence)
