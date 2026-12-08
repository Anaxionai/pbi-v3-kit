-- What: web_events rows whose customer_id has no order in sales.
-- Task: P2 task 12
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/tests/t03_orphan_customers.sql
-- Anonymous events (no customer_id) are not orphans.

-- TODO(task 12): rule and failing_rows. sales.customer_id holds NULL: x NOT IN (..., NULL) is never true.
