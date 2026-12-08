-- What: Revenue by calendar year: SUM(amount), cancellations included (net).
-- Task: P4 task 24
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_revenue.sql -W -s "|"
-- Query the report views only, as Power BI does. Keywords in upper case.

-- TODO(task 24): SUM(f.amount) for each d.year, report.fact_sales f joined to report.dim_date d on date_key, ordered by year.
