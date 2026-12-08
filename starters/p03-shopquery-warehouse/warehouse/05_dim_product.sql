-- What: dw.dim_product, one row per stock code (upper case, trimmed), plus the unknown product -1.
-- Task: P3 task 9
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/05_dim_product.sql

-- TODO(task 9): drop dw.fact_sales and dw.dim_product if they exist.

-- TODO(task 9): create dw.dim_product: product_key (an IDENTITY surrogate key), stock_code (unique), description, category.

-- TODO(task 9): insert the unknown member: key -1, UNKNOWN, Unknown product, Unknown.

-- TODO(task 9): load one row per UPPER(TRIM(stock_code)) from stage.orders, in stock-code order.
--   description: one per code, by the rule you wrote in model.md.
--   category: from stage.products; Not in lookup when the code is not there.
