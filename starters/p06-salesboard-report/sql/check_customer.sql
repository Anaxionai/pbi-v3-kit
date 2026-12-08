-- What: one customer's revenue and orders in fiscal year 2012, to match the Customer drillthrough page's cards (Q4).
-- Task: P6 task 11
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_customer.sql -W -s "|"
-- T-SQL on the P3 report views only. Keywords in upper case; name every column you select.
-- Use your Revenue rule (net of cancellations) and your Orders rule (no cancellations).
-- Filter on customer_id, not customer_key, so every history row of the customer counts.

-- TODO(task 11): revenue and orders of the customer you drilled through to, for d.fiscal_year = 2012,
--   report.fact_sales f joined to report.dim_date d (date_key) and report.dim_customer c (customer_key).
