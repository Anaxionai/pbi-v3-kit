-- What: checks of the silver and gold tables against the bronze control totals
-- Task: P12 task 8 (part 1) and task 9 (parts 2 and 3)
-- Run: in the lakehouse's SQL analytics endpoint (New SQL query), one part at a time; paste each result in evidence.md.
-- T-SQL (the endpoint speaks T-SQL, as SQL Server in P3). Keywords in upper case; name every column you select.
-- Desktop-only route: write the same three parts in DuckDB over lake/silver/*.parquet and lake/gold/*.parquet
-- (read_parquet), and say so in evidence.md.

-- Part 1: silver (task 8)
-- Per source_file of silver_ledger: lines and SUM(amount), to compare with the control totals of task 7.
-- Then the row counts of silver_budget, silver_accounts and silver_cost_centres.
-- TODO(task 8): lines and amount per source_file, ordered by source_file.
-- TODO(task 8): the row count of each of the other three silver tables, one row per table.

-- Part 2: gold against silver by financial year (task 9)
-- Join each side to gold_date on the posting date to get fiscal_year (FY2024-25 style).
-- Gold has daily totals: its lines are SUM(line_count), not COUNT(*).
-- TODO(task 9): per fiscal_year, gold's SUM(line_count) and SUM(amount) beside silver's COUNT(*) and SUM(amount).
-- TODO(task 9): the row count of gold_account.

-- Part 3: file month against posting month (task 9)
-- Silver by the month in the file name: LEFT(source_file, 7). Gold by the posting month: FORMAT(posting_date, 'yyyy-MM').
-- TODO(task 9): both sums per month side by side, only the months where they differ.
