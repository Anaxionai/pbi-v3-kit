-- What: the raw file without the first sheet's copy of December 2010: lines, units and amount, to compare with the fact (DuckDB).
-- Task: P3 task 10
-- Run in shopquery/:  duckdb -markdown < sql/reconcile_raw.sql
-- Reads ~/pbi-data/retail/online_retail_II.csv, the file P2 loaded.

-- TODO(task 10): the count, SUM of Quantity and SUM of Quantity * Price, without the rows of the sheet
--   'Year 2009-2010' dated from 2010-12-01. Price must be summed as a DECIMAL with 3 decimals, not a DOUBLE.
