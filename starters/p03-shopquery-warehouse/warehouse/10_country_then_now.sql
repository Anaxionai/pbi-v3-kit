-- What: sales by the customer's country on the day of the sale, against their country today.
-- Task: P3 task 12
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/10_country_then_now.sql

-- TODO(task 12): query 1: the CTEs at_sale and today, then one row per country with amount_at_sale, amount_today
--   and their difference, only where the difference is not 0, largest first.

-- TODO(task 12): query 2: the grand total of each way, with the same joins. Both must equal SUM(amount) of the fact.
