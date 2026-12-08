-- What: the six numbers of the Overview page for fiscal year 2011, with the same definitions as the measures.
-- Task: P4 task 26
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_page1.sql -W -s "|"
-- Query the report views only, as Power BI does. Keywords in upper case.

-- Revenue vs Target divides the revenue of named customers (customer_key other than -1) by the target from report.targets_monthly.
-- TODO(task 26): Revenue, Orders, Customers, Average Order Value, Target and Revenue vs Target for fiscal_year 2011.
