-- What: revenue per month, a running total, a year-to-date total that restarts each year, and the change on last month (in money and in percent with one decimal).
-- Task: P2 task 19
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/windows/w1_monthly_revenue.sql
-- Check: the last running total is 20,522,679.858; December 2011's year-to-date total is 9,831,894.344.

-- TODO(task 19): a CTE of monthly revenue, then the windows.
