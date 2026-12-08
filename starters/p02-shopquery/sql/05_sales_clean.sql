-- What: the sales_clean view: real sales only, as your profile decided.
-- Task: P2 task 8
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/05_sales_clean.sql
-- A view always reads the current sales table. Expected: 1,019,653 lines.

-- TODO(task 8): CREATE OR REPLACE VIEW sales_clean AS ... without C and A invoices, quantity above 0, price above 0. Then its line count and revenue.
