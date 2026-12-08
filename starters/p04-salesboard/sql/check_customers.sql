-- What: Customers by calendar year: customers with at least one line that is not a cancellation, counted by customer_id, without key -1.
-- Task: P4 task 24
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_customers.sql -W -s "|"
-- Query the report views only, as Power BI does. Keywords in upper case.

-- A customer who moved has two customer_key values after P3's history rows: count customer_id, through report.dim_customer.
-- TODO(task 24): write it the same way as check_revenue.sql.
