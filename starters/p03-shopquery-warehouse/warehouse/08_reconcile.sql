-- What: does the fact hold every staged line once? Counts, units and amount against stage, the unknown members and the ship days.
-- Task: P3 task 10
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/08_reconcile.sql

-- TODO(task 10): query 1: rows, SUM(quantity) and SUM(amount) of dw.fact_sales next to the same three from
--   stage.orders, and the three differences.

-- TODO(task 10): query 2: fact rows on customer -1, fact rows on product -1, and cancellation rows.

-- TODO(task 10): query 3: fact rows per number of ship days (the days between the sale date and the ship date).
