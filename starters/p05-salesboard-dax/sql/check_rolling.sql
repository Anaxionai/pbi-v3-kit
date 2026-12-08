-- What: a rolling 12-month revenue and a 3-month moving average by month, to match Revenue R12M and Revenue 3M Avg.
-- Task: P5 task 11
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_rolling.sql -W -s "|"
-- T-SQL on the P3 report views only. Keywords in upper case; name every column you select.
-- Frames: ROWS BETWEEN 11 PRECEDING AND CURRENT ROW (and 2 for three months). A window with fewer
-- months than it needs (COUNT(*) OVER the same frame) stays blank (NULL).

-- TODO(task 11): monthly revenue by year and month.
-- TODO(task 11): the 12-month SUM and the 3-month AVG over ROWS frames, NULL until each frame is full.
