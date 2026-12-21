"""Print the three counts shown on the project page, from outputs/register.db (built by build_outputs.py).

Run from the project folder:   python code\\pass_proof_strip_counts.py
"""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SQL = """
SELECT COUNT(*)                                                    AS comparisons,
       COUNT(DISTINCT figure_id)                                   AS figures,
       SUM(beyond_tolerance)                                       AS beyond_tolerance,
       SUM(CASE WHEN category = 'unexplained' THEN 1 ELSE 0 END)   AS no_cause_stated
FROM comparisons;
"""
con = sqlite3.connect(ROOT / "outputs" / "register.db")
cols = [d[0] for d in con.execute(SQL).description]
row = con.execute(SQL).fetchone()
for c, v in zip(cols, row):
    print("%-18s %s" % (c, v))
