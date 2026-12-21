-- Five questions on the reconciliation register.
-- Tables (created by code/build_outputs.py): sources, comparisons, observations, recompute_checks.
-- Portable SQL: runs unchanged on SQLite and PostgreSQL. See README for the two differences
-- to watch (type names on CREATE TABLE, and ROUND() on floating-point columns in PostgreSQL).

-- Q1. How many comparisons fall in each category?
SELECT category, COUNT(*) AS comparisons
FROM comparisons
GROUP BY category
ORDER BY comparisons DESC, category;

-- Q2. Which pairings of organisations produce the most exceptions (differences beyond the rounding tolerance)?
--     Each pairing is counted once, whichever side was recorded as A.
SELECT CASE WHEN family_a <= family_b THEN family_a ELSE family_b END AS organisation_1,
       CASE WHEN family_a <= family_b THEN family_b ELSE family_a END AS organisation_2,
       COUNT(*) AS exceptions,
       SUM(CASE WHEN category = 'unexplained' THEN 1 ELSE 0 END) AS unexplained
FROM comparisons
WHERE beyond_tolerance = 1
GROUP BY CASE WHEN family_a <= family_b THEN family_a ELSE family_b END,
         CASE WHEN family_a <= family_b THEN family_b ELSE family_a END
ORDER BY exceptions DESC, organisation_1, organisation_2;

-- Q3. Which five KSh-denominated exceptions have the largest absolute difference?
SELECT pair_id, item, period, val_a, val_b, ROUND(ABS(diff), 3) AS abs_diff_ksh_bn, category
FROM comparisons
WHERE unit = 'KSh bn' AND beyond_tolerance = 1
ORDER BY ABS(diff) DESC, pair_id
LIMIT 5;

-- Q4. Which figures reconcile completely, and which have at least one exception (beyond the rounding tolerance)?
SELECT figure_id,
       MIN(figure_name) AS figure_name,
       COUNT(*) AS comparisons,
       SUM(beyond_tolerance) AS exceptions
FROM comparisons
GROUP BY figure_id
ORDER BY exceptions DESC, figure_id;

-- Q5. Within a single publisher (different pages, or different vintages), how many
--     comparisons disagree, and how many of those have no documented cause?
SELECT kind,
       COUNT(*) AS comparisons,
       SUM(beyond_tolerance) AS exceptions,
       SUM(CASE WHEN category = 'unexplained' THEN 1 ELSE 0 END) AS unexplained
FROM comparisons
GROUP BY kind
ORDER BY kind;
