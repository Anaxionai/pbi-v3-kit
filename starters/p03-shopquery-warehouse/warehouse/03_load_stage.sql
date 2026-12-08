-- What: load the source files into the stage tables; safe to run again (each table is emptied first).
-- Task: P3 task 7 (orders and the three kit lookups), task 11 (the customer change batch)
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/03_load_stage.sql
--
-- BULK INSERT needs Windows paths with single backslashes. Print yours in Git Bash:
--   cygpath -w ~/pbi-data/shopquery         (sales.csv; customer_changes.csv from task 11)
--   cygpath -w ~/pbi-kit/data/salesdesk     (countries.csv, products.csv)
--   cygpath -w ~/pbi-kit/data/holidays      (holidays.csv)
-- The brief gives the WITH options to use for every file.

-- TODO(task 7): empty stage.orders, then BULK INSERT sales.csv into it.

-- TODO(task 7): the same for stage.countries, stage.products and stage.holidays from the kit's files.

-- TODO(task 11): empty stage.customer_changes, then BULK INSERT customer_changes.csv into it.

-- TODO(task 7): the row count of each stage table, then COUNT(*), SUM(quantity) and SUM(quantity * price)
--   of stage.orders, to compare with DuckDB's sales table.
