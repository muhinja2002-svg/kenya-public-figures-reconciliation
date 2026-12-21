# Do Kenya's published figures agree? 135 side-by-side checks

## Outcome

A check of 25 figures that Kenyan public bodies publish more than once found that 77 of 135 comparisons did not match beyond a stated rounding tolerance, and 33 of those 77 have no cause stated in the documents.

## Who this is for

Finance teams, analysts and journalists who quote figures from the National Treasury, the Central Bank of Kenya (CBK), the Kenya National Bureau of Statistics (KNBS) or the Sacco Societies Regulatory Authority (SASRA), and need to know which version to cite.

## The problem

The same figure often appears in two reports, two editions or two places in one document, and a reader cannot tell whether a gap is rounding, a revision, a different definition, a timing difference or something no document explains. One National Treasury review prints KSh 2,049.3 billion for spending from July to December 2025 in its summary and KSh 2,019.8 billion in its body (KSh is Kenya shillings). For external debt at June 2024 the Treasury review prints KSh 5,171.7 billion and the CBK annual report KSh 5,150.8 billion. Neither document states a cause.

## What was delivered

- A register of 135 comparisons across 25 figures, with page references for both sides.
- A written rule separating rounding from real differences, with a category for every gap.
- An Excel workbook where every difference, status and category is a live formula.
- Five SQL questions answered on the register.
- 48 arithmetic checks recomputing stated totals and growth rates from printed parts.

## Proof

- **135 comparisons across 25 figures.**
- **77 did not match beyond the stated tolerance** (half the coarser printed unit): 35 revisions, 33 with no cause stated, 4 definition, 3 timing and 2 roundings of 0.01.
- **33 with no cause stated** in the documents opened.

The other 58 comparisons matched exactly or within rounding.

## How it was checked

Each figure was read from the published document with its page reference and compared against the written rule. Exact-decimal Python, SQL and an Excel workbook all give the same counts, and stated totals and growth rates were recalculated from their printed parts. Hand checks are under Limits; the method, sources and commands are on the [verification page](verify.md).

## Limits

- 30 of 30 sampled values matched the pages, which still allows an error rate of about 10% in the group sampled (earlier Treasury review and CBK annual report values; 47 added later were not in the sample).
- A second sample of 15 values, the revised KNBS third-quarter figures and the IMF table for Kenya are pending.
- The inputs were read by hand and re-checked by a second calculation; the SASRA annual report was read by code.
- The 25 figures are a judgement sample. A gap with no cause stated may have a simple cause the documents do not give.
- The June 2024 row of Table 4.1.3 in a CBK statistical bulletin was re-read against the published PDF on 15 December 2026; it prints parts that do not add to its printed total, and comparisons using that row are counted above.

## Note on data

Every figure comes from a document its publisher released, plus one news article; some sources carry non-commercial reuse terms.

## Next step

To run the same comparison on two published documents that should agree, email them to muhinja2002@gmail.com; the result is a one-page list of figures that did not match, with page references.
