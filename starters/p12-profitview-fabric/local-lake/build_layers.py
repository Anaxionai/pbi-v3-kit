# /// script
# requires-python = ">=3.12"
# dependencies = ["duckdb==2.0.1", "pandas==3.1.1"]
# ///
"""Build ProfitView's bronze, silver and gold layers on your laptop: the Desktop-only route of P12.

Run it from your task folder in Git Bash (uv installs DuckDB and pandas for this script only):

    uv run profitview/local-lake/build_layers.py

It reads the files `make_ledger.py --student <your-id> --monthly` wrote to ~/pbi-data/profitview/
and writes three layers under ~/pbi-data/profitview/lake/:

    bronze/ledger/2024-04.csv ...      the monthly ledger files, unchanged          (task 7, land)
    bronze/budget/budget.csv           the budget, unchanged
    bronze/reference/chart_of_accounts.csv, cost_centres.csv
    silver/silver_ledger.parquet ...   four typed tables, as the dataflow writes them (task 8, silver)
    gold/gold_ledger.parquet ...       five tables for the P&L model, as nb_gold writes them (task 9, gold)

Task 11 copies next-month/2026-04.csv into bronze/ledger and next-month/budget-2026-04.csv into
bronze/budget by hand, then runs this script again: silver and gold are rebuilt from bronze.

Rules for every layer:
- Bronze is never edited: land() copies files, it never changes one.
- Read ids as text and amount as DECIMAL(18,2) (DuckDB read_csv with types = {...}); never as a float.
- Write Parquet with DuckDB (COPY ... TO ... (FORMAT parquet)), not with pandas: pandas needs pyarrow
  for Parquet, and Smart App Control may block pyarrow. DuckDB can read a pandas DataFrame by its
  variable name inside a query.
- Every run gives the same files: each function replaces its own outputs.
"""

from pathlib import Path

import duckdb

DATA = Path.home() / "pbi-data" / "profitview"
LAKE = DATA / "lake"
BRONZE = LAKE / "bronze"
SILVER = LAKE / "silver"
GOLD = LAKE / "gold"

SILVER_TABLES = [
    "silver_ledger",
    "silver_budget",
    "silver_accounts",
    "silver_cost_centres",
]
GOLD_TABLES = [
    "gold_ledger",
    "gold_budget",
    "gold_account",
    "gold_cost_centre",
    "gold_date",
]


def land() -> None:
    """Copy the source files into bronze, unchanged (task 7).

    From DATA/ledger/*.csv (24 files) to BRONZE/ledger/, DATA/budget.csv to BRONZE/budget/,
    DATA/chart_of_accounts.csv and DATA/cost_centres.csv to BRONZE/reference/. Create the folders
    if they are missing. Copy bytes (shutil.copy2), never read and rewrite a file.
    Do not copy next-month/: task 11 lands those two files by hand.
    """
    raise NotImplementedError(
        "TODO(task 7): copy the ledger, budget and reference files into bronze"
    )


def silver() -> None:
    """Read every bronze folder and write the four silver tables as Parquet (task 8).

    SILVER/silver_ledger.parquet: every file of BRONZE/ledger/ (read_csv with filename = true and the types
        above), plus source_file = the file name (2024-04.csv); one row per ledger line.
    SILVER/silver_budget.parquet: every file of BRONZE/budget/ (a folder, so budget-2026-04.csv joins),
        plus month_start = the first day of month, as a date.
    SILVER/silver_accounts.parquet: the chart of accounts; an empty parent_id is NULL.
    SILVER/silver_cost_centres.parquet: the cost centres, ids as text.
    Check afterwards: silver_ledger's lines and sum per source_file equal bronze_files.sql.
    """
    raise NotImplementedError("TODO(task 8): write the four silver tables from bronze")


def gold() -> None:
    """Read silver and write the five gold tables as Parquet (task 9), the same tables as nb_gold.

    GOLD/gold_ledger.parquet: one row per posting_date, account_id and cost_centre_id,
        amount = CAST(SUM(amount) AS DECIMAL(18,2)), line_count = COUNT(*).
    GOLD/gold_budget.parquet: month, month_start, account_group_id, cost_centre_id, amount.
    GOLD/gold_cost_centre.parquet: the cost centres.
    GOLD/gold_account.parquet: the chart's columns plus path, label, section, account_group, account
        and section_sort, account_group_sort, account_sort (whole numbers, 0 where empty), with pandas.
    GOLD/gold_date.parquet: one row per day over whole financial years around the posting dates:
        date, month_start, month_name, fiscal_month_no, fiscal_year (FY2024-25); dates, not timestamps.
    """
    raise NotImplementedError("TODO(task 9): write the five gold tables from silver")


def count_rows(folder: Path, tables: list[str]) -> None:
    """Print the row count of each Parquet table in folder."""
    for table in tables:
        path = folder / f"{table}.parquet"
        rows = duckdb.sql(
            f"SELECT COUNT(*) FROM read_parquet('{path.as_posix()}')"
        ).fetchall()[0][0]
        print(f"{folder.name}/{table}.parquet: {rows:,} rows")


def main() -> None:
    """Run the three layers in order and print each table's row count."""
    land()
    silver()
    count_rows(SILVER, SILVER_TABLES)
    gold()
    count_rows(GOLD, GOLD_TABLES)


if __name__ == "__main__":
    main()
