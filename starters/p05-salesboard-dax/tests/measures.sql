-- What: tests 1 to 3 of tests/measures.dax in T-SQL, the same columns, from the P3 report views.
-- Task: P5 task 13
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/tests/measures.sql -W -s "|"
-- Keywords in upper case; name every column you select. Use your measure definitions from P4 and P5: Orders and
-- Customers leave out cancellations, Customers leaves out the unknown customer -1.

-- Test 1: base and time measures by fiscal year.
-- Columns: fiscal_year, revenue, orders, customers, revenue_ytd, revenue_ly, revenue_yoy_pct
-- TODO(task 13): one row per fiscal year, window functions for YTD and LY.

-- Test 2: every calculation item by month, fiscal year 2012.
-- Columns: year, month, current_revenue, ytd, ly, ytd_ly, yoy_pct, rolling_12m, avg_3m
-- TODO(task 13): one row per month of fiscal 2012 (one column per item instead of one row per item is fine).

-- Test 3: shares and rank by country, fiscal year 2011.
-- Columns: country, revenue, revenue_share_pct, country_rank
-- TODO(task 13): one row per country, ordered by rank.
