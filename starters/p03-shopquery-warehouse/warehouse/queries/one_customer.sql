-- What: one moved customer's versions, with the fact rows and the amount of each version.
-- Task: P3 task 11
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/queries/one_customer.sql

-- TODO(task 11): pick one customer who moved, then list each of their versions (key, country, valid_from, valid_to,
--   is_current) with its number of fact rows and its SUM(amount).
