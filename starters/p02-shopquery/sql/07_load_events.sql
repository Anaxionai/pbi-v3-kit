-- What: load your web events into web_events and show the column types.
-- Task: P2 task 12
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/07_load_events.sql
-- Make the file first: uv run ~/pbi-kit/data/shop/make_events.py --student <your-id>
-- TODO(task 12): a comment in your own words: why event_time has no Z, and what a Z would do to the times and dates.

-- TODO(task 12): CREATE OR REPLACE TABLE web_events from ~/pbi-data/shopquery/web_events.csv, then DESCRIBE web_events.
