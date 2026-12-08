-- What: the row count of each of the four report views, to compare with Power BI's Table view.
-- Task: P4 task 8
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/row_counts.sql -W -s "|"
-- Query the report views only, as Power BI does. Keywords in upper case.

-- TODO(task 8): one COUNT_BIG(*) per view (fact_sales, dim_date, dim_product, dim_customer), joined with UNION ALL,
--   with a column that names the view.
