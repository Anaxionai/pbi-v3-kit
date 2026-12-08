# What: the cells of the Fabric notebook nb_gold, which writes the five gold tables from silver
# Task: P12 task 9 (step 11: export nb_gold as Python, or copy each cell under its # %% line)
# Where it runs: a PySpark notebook in profitview-<your-id> with profitview_<your_id> as its default lakehouse.
# In Fabric, spark is ready in every cell and %%sql at the top of a cell runs that cell as Spark SQL.
# Run all cells twice: the second run must give the same tables (CREATE OR REPLACE, mode("overwrite")).
# Desktop-only route: gold() in local-lake/build_layers.py does the same work with DuckDB and pandas.

# %% Cell 1: gold_ledger (%%sql)
# One row per posting_date, account_id and cost_centre_id, from silver_ledger.
# Columns: posting_date (date), account_id, cost_centre_id, amount (DECIMAL(18,2), the sum), line_count (lines in the row).
# TODO(task 9): CREATE OR REPLACE TABLE gold_ledger AS SELECT ... GROUP BY ...

# %% Cell 2: gold_budget and gold_cost_centre (%%sql)
# gold_budget: one row per month, account group and cost centre, from silver_budget.
#   Columns: month, month_start (date), account_group_id, cost_centre_id, amount.
# gold_cost_centre: one row per cost centre, from silver_cost_centres, every column.
# TODO(task 9): CREATE OR REPLACE TABLE gold_budget AS SELECT ...
# TODO(task 9): CREATE OR REPLACE TABLE gold_cost_centre AS SELECT ...

# %% Cell 3: gold_account (pandas)
# acc = spark.table("silver_accounts").toPandas(): 88 rows, one per node of the chart, four levels.
# Keep the chart's columns (account_id, account_name, parent_id, account_type, sign, level, sort_order) and add:
#   path                like P9's PATH: PL|4000|4200|4210 (the node's ancestors from the top, then itself)
#   label               account_id, a space, account_name: 4210 Sales returns online
#   section, account_group, account
#                       the label of path item 2, 3 and 4; empty where the path is shorter
#   section_sort, account_group_sort, account_sort
#                       the sort_order of path item 2, 3 and 4, as whole numbers, 0 where empty
#                       (empty numbers make pandas write floats, and createDataFrame may refuse them)
# Check: 88 rows; 4210 gives PL|4000|4200|4210, 4000 Revenue, 4200 Returns and discounts, sorts as P9's Account table.
# TODO(task 9): read silver_accounts and build path by walking parent_id up to the top.
# TODO(task 9): add label, the three levels and their sort columns.
# TODO(task 9): spark.createDataFrame(acc).write.mode("overwrite").saveAsTable("gold_account")

# %% Cell 4: gold_date (pandas)
# One row per day over whole financial years (1 April to 31 March) around silver_ledger's posting dates,
# so April 2026 adds the whole of FY2026-27 when its file lands.
# Columns: date, month_start, month_name (Apr, as P9), fiscal_month_no (April = 1), fiscal_year (FY2024-25).
# date and month_start must be dates, not timestamps (.dt.date), or the relationship to posting_date is refused.
# TODO(task 9): the first and last posting_date from silver_ledger, then the financial years around them.
# TODO(task 9): the five columns with pandas.date_range.
# TODO(task 9): spark.createDataFrame(dates).write.mode("overwrite").saveAsTable("gold_date")
