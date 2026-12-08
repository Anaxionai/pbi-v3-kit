-- What: the sales table: orders_raw without the first worksheet's copy of 1 to 9 December 2010.
-- Task: P2 task 7
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/04_sales.sql
-- Expected: 1,044,848 lines and 18,909,762.118, the kit README's control totals.

-- TODO(task 7): CREATE OR REPLACE TABLE sales AS ... (keep the second sheet's copy), then the line count and SUM(quantity * price).
