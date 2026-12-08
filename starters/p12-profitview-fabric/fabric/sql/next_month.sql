-- What: April 2026's ledger file on its own: lines and net profit, to compare with the report and the SQL endpoint
-- Task: P12 task 11
-- Run it in ~/pbi-data/profitview. From your task folder in Git Bash:
--   cd ~/pbi-data/profitview && duckdb -markdown < "$OLDPWD/profitview/fabric/sql/next_month.sql"; cd -
-- DuckDB. Read next-month/2026-04.csv with the same types as bronze_files.sql.
-- Net profit is minus the sum of amount (credits are negative), as P9's Net Profit.

-- TODO(task 11): the line count and -SUM(amount) of next-month/2026-04.csv, as two named columns.
