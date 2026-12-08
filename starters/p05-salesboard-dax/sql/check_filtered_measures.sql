-- What: Revenue, Gross Revenue, Cancelled Revenue and Revenue UK by fiscal year, to match measures/filters.dax.
-- Task: P5 task 8
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_filtered_measures.sql -W -s "|"
-- T-SQL on the P3 report views only, as Power BI reads them. Keywords in upper case; name every column you select.
-- Revenue is net (sales and cancellations). Revenue UK uses the customer's country on the sale's customer version.

-- TODO(task 8): one row per d.fiscal_year from report.fact_sales f joined to report.dim_date d (date_key)
--   and report.dim_customer c (customer_key): the four sums, ordered by fiscal_year.
