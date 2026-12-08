-- What: the view report.targets_monthly over stage.targets (loaded from targets.csv with SSMS Import Flat File).
-- Task: P4 task 23
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/targets_monthly.sql -W -s "|"
-- Query the report views only, as Power BI does. Keywords in upper case.

-- TODO(task 23): CREATE OR ALTER VIEW report.targets_monthly with the columns country, month_start and target named.
