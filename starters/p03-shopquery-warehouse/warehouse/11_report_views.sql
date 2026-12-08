-- What: the report views Power BI reads in P4: a stable door over dw, with every column named.
-- Task: P3 task 13
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/11_report_views.sql
-- P4 relies on these four names and on dw's column names.

-- TODO(task 13): report.fact_sales over dw.fact_sales, every column named. Then GO.

-- TODO(task 13): report.dim_date and report.dim_product in the same way.

-- TODO(task 13): report.dim_customer: every version with valid_from, valid_to and is_current,
--   plus current_country (the country of the same customer's current row).

-- TODO(task 13): end with the row count of each of the four views.
