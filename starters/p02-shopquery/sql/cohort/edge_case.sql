-- What: a tiny test_sales table on which a cohort query must give 2 customers, 100% then 50%.
-- Task: P2 task 20
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/cohort/edge_case.sql
-- retention_ai.sql (the chat AI's answer, saved unchanged) is yours to add.

-- TODO(task 20): CREATE OR REPLACE TABLE test_sales with the columns both cohort queries use: customer 1 orders twice on 2011-01-05 and once on 2011-02-10; customer 2 once on 2011-01-20. Then run copies of retention.sql and retention_ai.sql on it.
