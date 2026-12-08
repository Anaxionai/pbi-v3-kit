-- What: monthly cohort retention as one view of named steps: customer_months, first_month, cohort_size, activity, then the final SELECT.
-- Task: P2 task 20
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/cohort/retention.sql
-- Columns: cohort month, month number, cohort customers, active customers, retention percent (one decimal).

-- TODO(task 20): CREATE OR REPLACE VIEW retention AS WITH ... on sales_clean lines with a customer. Month 0 must be 100.0 for every cohort.
