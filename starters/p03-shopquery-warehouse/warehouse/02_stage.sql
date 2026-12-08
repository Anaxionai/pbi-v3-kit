-- What: the typed stage tables that hold each source file as it arrived.
-- Task: P3 task 7
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/02_stage.sql
-- Each table is dropped and created again, so the file can run again.

-- TODO(task 7): stage.orders: P2's ten sales columns in the same order as sales.csv
--   (invoice, stock_code, description, quantity, invoice_date, price, customer_id, country, source_sheet, source_row).
--   Price is a DECIMAL with 3 decimals, the date a date and time type, customer_id may be empty.
--   Primary key: (source_sheet, source_row).

-- TODO(task 7): stage.countries and stage.products with the columns of the kit's countries.csv and products.csv.

-- TODO(task 7): stage.holidays with the columns of the kit's holidays.csv (date, name, region).

-- TODO(task 7): stage.customer_changes (customer_id, country, changed_on): empty until task 11 loads it.
