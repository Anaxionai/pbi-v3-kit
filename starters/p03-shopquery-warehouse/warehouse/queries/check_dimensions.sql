-- What: row counts, the date range, the unknown members, repeated source keys and the mix of categories and regions in the three dimensions.
-- Task: P3 task 9
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/queries/check_dimensions.sql

-- TODO(task 9): the row count of each dimension.

-- TODO(task 9): the first and last full_date.

-- TODO(task 9): the unknown member -1 of dw.dim_product and of dw.dim_customer.

-- TODO(task 9): any stock_code and any customer_id on two rows (both queries must return no rows).

-- TODO(task 9): products per category, and customers per region.
