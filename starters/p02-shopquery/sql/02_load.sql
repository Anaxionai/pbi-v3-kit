-- What: load the orders file into orders_raw, then count the lines.
-- Task: P2 task 7 (done for you)
-- Run in shopquery/:  duckdb ~/pbi-data/shopquery/shop.duckdb < sql/02_load.sql
-- The file is MAP's download. Missing? uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail
-- Expected count: 1067371. Run it once: a second run stops on the primary key (run 01_create.sql first to start again).
-- The ten file columns are named, in the order of orders_raw: a saved table never takes SELECT *,
-- so a new column in the file cannot break the load. "Customer ID" has a space, so it is quoted.

INSERT INTO orders_raw
SELECT Invoice, StockCode, Description, Quantity, InvoiceDate, Price, "Customer ID", Country, Sheet, SheetRow
FROM read_csv('~/pbi-data/retail/online_retail_II.csv', header = true);

SELECT COUNT(*) AS rows_loaded
FROM orders_raw;
