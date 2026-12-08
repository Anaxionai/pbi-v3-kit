-- What: SUM(target) by fiscal year and by country, to compare with the measure Target.
-- Task: P4 task 23
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_targets.sql -W -s "|"
-- Query the report views only, as Power BI does. Keywords in upper case.

-- TODO(task 23): SUM(target) by fiscal year: join report.dim_date on full_date = month_start.
-- TODO(task 23): SUM(target) by country.
