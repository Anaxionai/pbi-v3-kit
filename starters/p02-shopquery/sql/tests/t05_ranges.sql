-- What: sales_clean lines with quantity above 10,000 or price above 1,000; web events before 2009-12-01 or after 2011-12-09; any event_name outside the five funnel steps.
-- Task: P2 task 12
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/tests/t05_ranges.sql

-- TODO(task 12): one row per rule: rule and failing_rows.
