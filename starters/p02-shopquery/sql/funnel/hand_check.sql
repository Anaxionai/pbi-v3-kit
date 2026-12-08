-- What: sessions per event_name for the sessions whose first event is on 2011-03-15, without the funnel's steps.
-- Task: P2 task 21
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/funnel/hand_check.sql

-- TODO(task 21): COUNT(DISTINCT session_id) per event_name; then the sessions whose first and last events fall on different dates.
