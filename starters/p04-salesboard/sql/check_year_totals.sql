-- What: lines and SUM(amount) by calendar year and by fiscal year, to compare with tests/year_totals.dax.
-- Task: P4 task 21
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_year_totals.sql -W -s "|"
-- Query the report views only, as Power BI does. Keywords in upper case.

-- TODO(task 21): lines and SUM(f.amount) by d.year, joining report.fact_sales f to report.dim_date d.
-- TODO(task 21): the same by d.fiscal_year.
