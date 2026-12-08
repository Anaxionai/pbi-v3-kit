-- What: how many batch rows are new customers, moves and rows with no change, compared with the current rows of dw.dim_customer.
-- Task: P3 task 11
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/queries/classify_changes.sql

-- TODO(task 11): one row per kind (new customer, move, no change) with its number of batch rows.
