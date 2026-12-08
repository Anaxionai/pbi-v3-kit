-- What: dw.fact_sales, one row per invoice line, with surrogate keys, the sale date and the ship date.
-- Task: P3 task 10 (task 11 changes the customer lookup to the version valid on the sale date)
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/07_fact_sales.sql
-- It takes 1 to 3 minutes on a laptop. Wait for the rows-affected line.

-- TODO(task 10): drop and create dw.fact_sales with the ten columns of your model (invoice_no, line_no, date_key,
--   ship_date_key, product_key, customer_key, quantity, unit_price, amount, is_cancellation),
--   PRIMARY KEY (invoice_no, line_no) and a REFERENCES to its dimension on each key column.

-- TODO(task 10): load it from a CTE over stage.orders: line_no numbers each invoice's lines, amount is quantity * price,
--   is_cancellation is 1 for invoices that start with C.
--   Ship date: the sale date + 2 days (region United Kingdom or Unknown), + 4 (Europe), + 7 (elsewhere).
--   Every staged line must arrive once, including the lines with no customer (key -1).

-- TODO(task 11): find the customer version valid on the sale date (valid_from and valid_to, half-open).

-- TODO(task 10): end with the row count of dw.fact_sales.
