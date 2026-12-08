-- What: the same two results as tests/same-results.dax, from the raw Parquet files, to prove the model to the penny
-- Task: P13 task 9 (steps 4 to 6)
-- Run from the task folder:
--   duckdb -markdown -c ".read salesboard/scale/tests/same-results.sql"
-- DuckDB. Keywords in upper case; name every column you select.
-- Read the facts with read_parquet('~/pbi-data/salesboard-scale/fact_sales/*.parquet') and join the dimension
-- files (dim_date.parquet on date_key, dim_customer.parquet on customer_key) from the same folder.
-- Follow your measure definitions in salesboard/measures/base.dax: which lines Revenue and Units add up,
-- whether cancellations count, and how Orders are counted. Round each result to 2 decimals.

-- Query 1: by year.
-- TODO(task 9): Revenue, Units and Orders by year, ordered by year.

-- Query 2: by country and year.
-- TODO(task 9): Revenue, Units and Orders by country and year, ordered by country, then year.
