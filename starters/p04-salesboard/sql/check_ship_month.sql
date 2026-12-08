-- What: SUM(amount) by the year and month of the ship date, to compare with Revenue by Ship Date.
-- Task: P4 task 22
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_ship_month.sql -W -s "|"
-- Query the report views only, as Power BI does. Keywords in upper case.

-- TODO(task 22): join the date view on ship_date_key, not date_key.
