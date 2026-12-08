-- What: is report.dim_date ready to be Power BI's date table, does every fact date find a day, and what are the totals per fiscal year?
-- Task: P3 task 13
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/queries/check_report.sql
-- Query the report views only, as Power BI will.

-- TODO(task 13): day rows, distinct days, the first and last day, the days in that range, and the number of holidays.

-- TODO(task 13): the first and last day and the number of days of each fiscal year.

-- TODO(task 13): fact rows whose date_key or ship_date_key finds no day.

-- TODO(task 13): SUM(amount) per fiscal year by date_key, then the same by ship_date_key.
