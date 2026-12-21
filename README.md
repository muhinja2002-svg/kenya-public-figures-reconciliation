# Do Kenya's published figures agree? 135 side-by-side checks

135 comparisons across 25 figures published by the National Treasury, CBK, KNBS and SASRA.
77 did not match beyond a stated tolerance; 33 of those have no cause stated in the documents.

- `site/`: the project page and how it was verified
- `code/`, `sql/`: the tolerance rule, workbook builder, charts, PDF checks and SQL questions

## The data is not in this repository

The register holds real values transcribed from the publishers' documents, some under
non-commercial terms. It is not published here, so the data scripts and the automated tests
cannot be run from this repository alone. The method and sources are in `site/verify.md`.

`build_outputs.py` also imports `recompute.py`, which holds typed values and is left out.
The PDF checks need the publishers' PDFs, downloaded by you, plus the register.

## Licence

Code: MIT (see `LICENSE`). Data stays under its publishers' terms (see `SOURCES.md`).

Rawlings Muhinja | Independent Financial Analysis
