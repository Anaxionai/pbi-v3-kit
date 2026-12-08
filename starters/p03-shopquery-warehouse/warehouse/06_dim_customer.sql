-- What: dw.dim_customer, one row per known customer plus the unknown customer -1; from task 11 one row per customer version (SCD type 2).
-- Task: P3 task 9, task 11
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/06_dim_customer.sql

-- TODO(task 9): drop dw.fact_sales and dw.dim_customer if they exist.

-- TODO(task 9): create dw.dim_customer: customer_key (an IDENTITY surrogate key), customer_id (not UNIQUE:
--   task 11 gives one customer two rows), country, region.

-- TODO(task 11): add valid_from, valid_to and is_current, each NOT NULL with the default the brief gives.

-- TODO(task 9): insert the unknown member: key -1, id -1, country Unknown, region Unknown.

-- TODO(task 9): load one row per customer_id that is not NULL, in id order, with one country by the rule in
--   model.md (13 customers have two). region: from stage.countries; Unknown when the country is not there.
