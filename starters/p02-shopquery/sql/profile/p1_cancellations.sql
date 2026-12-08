-- What: how many lines and invoices are cancellations (the invoice starts with C)?
-- Task: P2 task 8 (done for you: a worked example of the style)
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/profile/p1_cancellations.sql
-- Reads the sales table (without the overlap), not orders_raw.

SELECT COUNT(*)                AS cancellation_rows,
       COUNT(DISTINCT invoice) AS cancelled_invoices
FROM sales
WHERE invoice LIKE 'C%';
