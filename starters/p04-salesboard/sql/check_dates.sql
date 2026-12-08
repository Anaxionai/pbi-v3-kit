-- What: is report.dim_date complete: first and last full_date, rows, days between them; and does every sale date and ship date find a day?
-- Task: P4 task 21
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_dates.sql -W -s "|"
-- Query the report views only, as Power BI does. Keywords in upper case.

-- TODO(task 21): the first and last full_date, the row count and DATEDIFF(DAY, first, last) + 1.
-- TODO(task 21): the report.fact_sales rows whose date_key, and whose ship_date_key, are not in report.dim_date (NOT EXISTS).
