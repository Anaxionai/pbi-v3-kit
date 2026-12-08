-- What: revenue, share of the total and rank by country for fiscal year 2011, to match measures/shares.dax.
-- Task: P5 task 9
-- Run from the task folder:
--   sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_shares.sql -W -s "|"
-- T-SQL on the P3 report views only. Keywords in upper case; name every column you select.
-- Window functions: the share divides by SUM(...) OVER (), the rank uses RANK() OVER (ORDER BY ... DESC).

-- TODO(task 9): revenue by c.country for d.fiscal_year = 2011, with its share of all countries and its rank, ordered by rank.
