-- What: the checkout funnel on web_events_clean: sessions per step, conversion from the step before, sessions lost and share of the start.
-- Task: P2 task 21
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/funnel/funnel.sql
-- Steps in order: 1 view_item, 2 add_to_cart, 3 begin_checkout, 4 add_payment_info, 5 purchase.
-- Count sessions, not events. The biggest drop is the lowest conversion from the step before.

-- TODO(task 21): one query of named steps: sessions (one row per session_id, with session_date and the flags s1 to s5), step_counts (one row per step: step_no, step, sessions), then the final SELECT.
