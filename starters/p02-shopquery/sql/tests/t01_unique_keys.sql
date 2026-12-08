-- What: event_id values that sit on more than one row of web_events.
-- Task: P2 task 12
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/tests/t01_unique_keys.sql
-- Output shape of every test file: two columns, rule (text) and failing_rows (a count), one row per rule.

-- TODO(task 12): one row per rule: rule and failing_rows (0 means pass).
