-- What: logged-in purchase events with no sales invoice (not C) by that customer on that date.
-- Task: P2 task 12
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/tests/t04_purchases_have_orders.sql

-- TODO(task 12): rule and failing_rows. Compare dates, not times: event_time is UTC and invoice_date is UK time.
