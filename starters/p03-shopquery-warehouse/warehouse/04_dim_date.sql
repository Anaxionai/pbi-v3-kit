-- What: dw.dim_date, one row per day from 2009-01-01 to 2011-12-31, with calendar columns, and from task 13 the fiscal year and a holiday flag.
-- Task: P3 task 9 (calendar columns), task 13 (fiscal_year, fiscal_month, is_holiday)
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/04_dim_date.sql
-- The fact will point at this table: drop dw.fact_sales first, then this table. 07 builds the fact again.

-- TODO(task 9): drop dw.fact_sales and dw.dim_date if they exist.

-- TODO(task 9): create dw.dim_date: date_key (whole number like 20101201, the key), full_date (unique),
--   year, month, month_name, quarter; every column NOT NULL.

-- TODO(task 9): fill it with one row per day for 1,095 days from 2009-01-01 (a CTE over GENERATE_SERIES, as in the card).

-- TODO(task 13): add fiscal_year (named by the year it ends: 1 April 2010 to 31 March 2011 is 2011),
--   fiscal_month (1 is April, 12 is March) and is_holiday (1 on an England and Wales bank holiday in stage.holidays).
--   Put GO after the CREATE TABLE: SQL Server checks a whole batch against the old dw.dim_date before it runs,
--   so an INSERT that names the new columns fails with "Invalid column name" while the old table still exists.
