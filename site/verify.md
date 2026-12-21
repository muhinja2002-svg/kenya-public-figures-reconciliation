# How this was verified

This page records how the three figures on the [project page](page.md) were produced and re-checked: 135 comparisons across 25 figures, 77 that did not match beyond the stated tolerance, and 33 with no cause stated. Findings are factual: figures did not match, or a cause could not be verified. Nothing here says why a publisher printed a number.

## Sources

Every source is a document its publisher released, apart from one news article. Values are held as short as-printed extracts with page references; the documents themselves are not republished. Where no licence statement was seen, that is recorded here rather than assumed.

| Source | Link | Date accessed | Licence note |
|---|---|---|---|
| National Treasury, Quarterly Economic and Budgetary Review, first half FY2025/26 | https://treasury.go.ke/sites/default/files/QEBRs/Second%20QEBR%20report%20in%202025-26%20FY.pdf | 2026-12-05 | The report says it may be reproduced without restriction with acknowledgement (p. iv). Tables 4-9 and 13 are images and were not read. |
| Central Bank of Kenya, Annual Report and Financial Statements 2025/26 | https://www.centralbank.go.ke/uploads/cbk_annual_reports/1569079848_2026%20Annual%20Report.pdf | 2026-12-05 | No licence statement seen in the pages read; short extracts with page references only. |
| Central Bank of Kenya, Statistical Bulletin, June 2025 | https://www.centralbank.go.ke/uploads/statistical_bulletin/1771120740_Statistical%20Bulletin%20-%20June%202025.pdf | 2026-12-09 | No licence statement recorded. |
| KNBS, Economic Survey 2026, Chapter 2 National Accounts (xlsx) | https://www.knbs.or.ke/wp-content/uploads/2026/10/Chapter-2-National-Accounts.xlsx | 2026-12-09 | No licence line in the workbook; the KNBS release page lists CC BY-NC 4.0. |
| KNBS, Economic Survey 2026, Chapter 4 Money, Banking and Finance (xlsx) | https://www.knbs.or.ke/wp-content/uploads/2026/10/Chapter-4-Money-Banking-and-Finance.xlsx | 2026-12-09 | No licence line in the workbook. |
| KNBS, Quarterly Gross Domestic Product, third quarter 2025 (release GDP/3/2025) | https://repository.knbs.or.ke/handle/knbs-ke-repo/692 | 2026-12-09 | The release page lists CC BY-NC 4.0. |
| KNBS National Statistical Repository (licence notice) | https://repository.knbs.or.ke/ | 2026-12-05 | The page states non-commercial reuse with attribution (CC BY-NC 4.0). |
| SASRA, Quarterly Statistical and Soundness Report, Q4 2025 | SASRA website (direct link not recorded) | 2026-12-09 | No licence statement recorded. |
| SASRA, SACCO Supervision Annual Report 2025 | SASRA website (direct link not recorded) | 2026-12-11 | No licence statement recorded. Tables were read by code; the PDF is not copied into the project. |
| IMF, World Economic Outlook, April 2026 (release page; date only) | https://www.imf.org/en/publications/weo/issues/2026/04/14/world-economic-outlook-april-2026 | 2026-12-09 | No licence statement recorded. The Kenya table has not been opened. |
| State Department for Economic Planning, Economic Survey 2026 launch page | https://planning.go.ke/node/272 | 2026-12-05 | Government web page. |
| The Star, news article, 30 Apr 2026 | https://www.the-star.co.ke/news/2026-04-30-economy-creates-822100-new-jobs-despite-slowdown | 2026-12-05 | News article; cited, not republished. |
| Central Bank of Kenya, Monetary Policy Committee press release, meeting of 9 December 2026 | https://centralbank.go.ke/wp-content/uploads/comm_12749/MPC-Press-Release-Meeting-of-December-9-2026-1.pdf | 2026-12-14 | Press release; the rate is quoted with its date and source. |

## Method

1. **Choose the figures.** 25 figures that at least two documents report: the policy rate; inflation; interest rates; quarterly, annual and sector real GDP growth; domestic, external and total public debt; domestic financing; reserves cover; debt to GDP; fiscal outturn; private-sector credit; Sacco assets, deposits and loans; and nominal GDP.
2. **Record each source** with how it was opened and its status.
3. **Read each value** with its page or table reference, the text as printed and the precision printed. Units are normalised (KSh million to billion or trillion). Treasury and CBK annual report values were typed by hand from the PDF text. KNBS, SASRA quarterly report and CBK bulletin values were keyed by hand into CSV files and read by code. SASRA annual report values were read from the PDF by code.
4. **Pair the values.** 135 pairs: 89 across publishers and 46 inside one publisher (different pages, documents or editions).
5. **Apply the tolerance rule.** Difference = A minus B. Tolerance = half the coarser printed unit. Zero is a match; inside tolerance is rounding; anything larger is beyond tolerance, even when it is later explained as rounding of summed parts.
6. **Classify each gap beyond tolerance** as definition, timing, revision, rounding of summed parts or no cause stated, with an evidence level (documented, partial or none). "No cause stated" is used whenever the documents opened state no cause.
7. **Load the register into SQLite** and answer five questions in SQL.
8. **Build the exceptions workbook** with live formulas for difference, tolerance, status and category.
9. **Recompute 48 stated figures** by arithmetic from other printed figures.
10. **Check against the pages** with a hand check, a text search of the PDFs and a page-level check (see Check results).

## Recomputing the three figures

| Figure on the page | Rule | Result |
|---|---|---|
| Comparisons | One row per pair of published values | 135 |
| Figures | Distinct figure identifiers | 25 |
| Beyond the stated tolerance | Absolute difference greater than half the coarser printed unit | 77 |
| No cause stated | Beyond tolerance and classified "no cause stated" | 33 |

The same counts come from exact-decimal Python, from SQL on a SQLite database of the register, and from the Excel workbook. The SQL:

```sql
SELECT COUNT(*)                                                  AS comparisons,
       COUNT(DISTINCT figure_id)                                 AS figures,
       SUM(beyond_tolerance)                                     AS beyond_tolerance,
       SUM(CASE WHEN category = 'unexplained' THEN 1 ELSE 0 END) AS no_cause_stated
FROM comparisons;
```

How the 135 comparisons fall by category:

| Category | Comparisons |
|---|---|
| Matched exactly | 39 |
| Rounding (19 inside the tolerance, plus 2 beyond it that are rounding of summed parts) | 21 |
| Revision | 35 |
| Definition | 4 |
| Timing | 3 |
| No cause stated | 33 |
| Total | 135 |

Of the 35 revisions, 27 have both versions seen in primary files; 8 rest on one version only.

## Check results

| Check | Result |
|---|---|
| Hand check of 30 values against the cited pages (8 December 2026) | 30 of 30 matched. With no errors in 30, the true error rate could still be about 10% (3 divided by 30). The 30 were a seeded draw made when the register held 70 comparisons. |
| Text search of 108 Treasury and CBK annual report values in the PDF text | 108 of 108 found. The search looks for the number anywhere in the document, so it shows presence, not position; 20 values appear on six or more pages. |
| Page-level check of CBK annual report values on their cited pages | 80 of 80 found on the cited page. For small numbers and chart labels this shows the figure is on the page, not that it is the right one on it. |
| Arithmetic checks: stated totals and growth rates recomputed from printed parts | 48 checks: 35 pass, 7 fail, 6 information only. Six of the failures are stated figures that do not follow from their own printed parts; one is the open reading under Limitations. |
| Exceptions workbook | 2,151 formulas, no errors after a recalculation in a second spreadsheet program. |
| Automated tests | 26 pass. A clean rebuild from the value files reproduced the register, comparison, exception, check and summary files identically. |

Rates and prices agreed. All 16 comparisons of the policy rate, headline, core and non-core inflation, the 91-day Treasury bill rate and the lending rate across the Treasury review, KNBS and CBK agreed: 11 exactly and 5 within rounding. The Central Bank Rate was 9.0 percent as at December 2025 (Treasury review p. 4 para 15; CBK annual report p. 23 section 5.1). It is 8.75 percent as at 9 December 2026 (CBK Monetary Policy Committee press release, link in the table above, opened 14 December 2026).

Example gaps, each with no cause stated except the last:

| Item | One document | Another document |
|---|---|---|
| Expenditure and net lending, July to December 2025 (KSh billion) | Treasury review summary, p. ix item 9: 2,049.3 | Treasury review body, p. 13 para 35: 2,019.8 |
| External debt, June 2024 (KSh billion) | Treasury review Table 10, p. 23: 5,171.7 | CBK annual report Table 3.6, p. 17: 5,150.8 |
| Real GDP growth, third quarter 2025 (percent) | KNBS quarterly release, p. 2: 4.9 | KNBS Economic Survey workbook: 4.8 (a revision; both versions seen in KNBS files) |

The Treasury review also states that public debt grew 11.19 percent from December 2024 to December 2025; its own Table 10 gives 12.59 percent.

## Reproduce

The project folder (code, value files and tests) is supplied on request at muhinja2002@gmail.com. From a clean copy of it, in Windows PowerShell with Python 3.11 or later:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python code\seed_register.py          # reads data-sample\inputs\*.csv, writes the register files
python code\recompute.py              # outputs\recompute_checks.csv (the arithmetic checks)
python code\build_outputs.py          # register.db, SQL answers, exceptions workbook
python code\pass_proof_strip_counts.py   # prints the three counts: 135, 25, 77, 33
python -m pytest code\tests -q        # automated tests
```

The workbook recalculates when Excel opens it. To repeat the text search against the PDFs, download the two documents into a `pdfs` folder and run `python code\extract_check.py` with the two file paths (see the project README).

## Limitations

- **Hand check.** 30 of 30 sampled values matched the pages, which still allows an error rate of about 10% in the group sampled: the 114 Treasury review and CBK annual report values in the register when the 30 were drawn. The 47 values from those two documents added since, and the values from the other documents, were not in that sample. A second sample of 15 values, the revised KNBS third-quarter sector figures and the IMF table for Kenya are pending.
- **How inputs were read.** The inputs were read by hand and re-checked by a second calculation. Treasury and CBK annual report values were typed from the PDF text; KNBS, SASRA quarterly report and CBK bulletin values were keyed by hand into files and read by code; the SASRA annual report was read by code.
- **Text search.** It shows a number is in the document, not that it is on the cited page.
- **Unread tables.** Tables 4-9 and 13 of the Treasury review are images and were not read.
- **Revisions.** "Revision, partial" means a source shows the earlier figure and a later edition shows a different one, but the restated KNBS cell was not collected (8 comparisons).
- **Later revisions.** The SASRA annual report says audited statements approved later are adjusted the following year (p. 174), so its 2025 figures may themselves be revised. The SASRA quarterly report has no link on record, and its release date is not established.
- **No cause stated.** A gap with no cause stated may have a simple cause the documents do not give. The classification records what could be shown, not what is likely.
- **Sample of figures.** The 25 figures are a judgement sample, not a census.
- The June 2024 row of Table 4.1.3 in a CBK statistical bulletin was re-read against the published PDF on 15 December 2026; it prints parts that do not add to its printed total, and comparisons using that row are counted above.

## Published work on the same problem

Links re-opened on 14 December 2026.

- [PesaCheck, IJNet, 30 Oct 2018](https://ijnet.org/en/story/pesacheck-kenya-first-fact-checking-organization): a Kenyan fact-checking organisation that checks budget and public-finance claims against documents. Listed as comparable work, with no connection to this project.
- [Sacco Review, 26 Feb 2026](https://saccoreview.co.ke/sasra-report-sacco-total-assets-hit-ksh-1-21-trillion-mark/): reports SASRA's end-2025 asset and deposit figures, which is how figures from a regulator's report reach readers.
- [The Star, 30 Apr 2026](https://www.the-star.co.ke/news/2026-04-30-economy-creates-822100-new-jobs-despite-slowdown): gives Sh16.2 trillion in a sentence about 2025 growth; KNBS Table 2.1 shows that level is for 2024.
