-- What: fiscal year 2011 revenue of France, Germany, EIRE and United Kingdom, to match each row-level security test
-- Task: P11 task 10
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_rls.sql -W -s "|"
-- T-SQL on the P3 report views only (report.fact_sales, report.dim_customer, report.dim_date).
-- Keywords in upper case; name every column you select.
-- Revenue is your P4 Revenue: the sum of amount over sales and cancellation lines (net).
-- A role on Country filters Customer by Customer[country]: use the customer row's country, not current_country.

-- TODO(task 10): revenue by country for fiscal_year = 2011 and the four countries, one row each, ordered by country.
