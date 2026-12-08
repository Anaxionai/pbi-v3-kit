# ProfitView Guided starter (P9)

A half-built `profitview/` folder for Guided students: the folders, one file for every query, measure, DAX test and SQL file the tasks ask for, each with its header and a TODO line that names the task, and the headings of `model.md`, `report.md` and `excel/forecast.md`.

It holds **no data, no Power BI project and no answers**. You still make the project in Power BI Desktop, write every query, measure, test and SQL statement, and fill every heading.

## Copy it in (task 7)

In Git Bash, inside task 7's folder:

```bash
cp -r ~/pbi-kit/starters/p09-profitview profitview
```

This file comes with it as `profitview/STARTER.md`; delete it when you no longer need it. From task 8 on, copy your own `profitview/` folder forward with the `tar` line in each brief.

Then make your data (task 7, "Before you start") and save the new Power BI project into this folder: File > Save as > Power BI project files, `profitview/ProfitView.pbip`. Desktop adds `ProfitView.Report/` and `ProfitView.SemanticModel/` beside the files below.

## What is included

| Path | What it is |
|---|---|
| `queries/data-folder.pq`, `ledger.pq`, `budget.pq`, `account.pq`, `cost-centre.pq`, `date.pq` | One file per Power Query query: what the query must end with. You paste the M from Advanced Editor |
| `measures/pnl.dax`, `variance.dax`, `forecast.dax`, `whatif.dax` | The measures of each display folder by name, what each must return, and the `EVALUATE` checks to write |
| `tests/row_counts.dax`, `tests/reconcile.dax` | The two DAX queries that prove the model against the files |
| `sql/row_counts.sql`, `monthly_revenue.sql`, `reconcile_pnl.sql`, `late_lines.sql`, `reversals.sql` | DuckDB files with their `-- What:` and `-- Task:` lines and no statement |
| `model.md`, `report.md` | The headings the tasks fill |
| `excel/forecast.md` | The headings and the empty six-month table of task 10 |
| `docs/screenshots/` | Empty (a `.gitkeep` keeps it in Git) |

`evidence.md`, `NOTES.md` and `AI_LOG.md` sit in each task's folder, next to `profitview/`, as the briefs say: they are not in the starter. `README.md` is written in the wrap-up (task 13).

## Open and run it

- **DuckDB files:** from the task folder, `duckdb -markdown -f profitview/sql/<file>.sql`. Every file reads the CSVs in `~/pbi-data/profitview/` with `read_csv`; the data README's two type rules apply to every one of them.
- **DAX files:** open DAX query view in Power BI Desktop, paste the whole file, select **Run**. Each file is one query: `DEFINE` with its measures, then `EVALUATE`.
- **M files:** they are copies for reading and review. Power BI Desktop never reads them; the query itself lives in the project.

A file that holds only comments runs and returns nothing. That is how it ships.

## Every TODO

| Task | File | What you write |
|---|---|---|
| 7 | `queries/data-folder.pq` | The text parameter `DataFolder` |
| 7 | `queries/ledger.pq`, `budget.pq`, `account.pq`, `cost-centre.pq` | The four CSV queries through `DataFolder`, with exact types; `Month Start` in `Budget`; `null` parents in `Account` |
| 7 | `queries/date.pq` | The `Date` query, 1 April 2024 to 31 March 2026, and its five columns |
| 7 | `tests/row_counts.dax` | Row count and `SUM` of `amount` for `Ledger` and `Budget` |
| 7 | `sql/row_counts.sql` | The same four numbers in DuckDB |
| 7 | `model.md` | Tables and grain, the diagram, the relationships, why the budget has its own grain |
| 8 | `measures/pnl.dax` | `Actual Raw`, `Actual`, `Revenue`, `Cost of Sales`, `Gross Profit`, `Operating Profit`, `Net Profit`, and two `EVALUATE` checks |
| 8 | `model.md` | The level columns and their sort columns |
| 8 | `report.md` | The P&L page |
| 9 | `measures/variance.dax` | `Budget Raw`, `Budget`, `Variance`, `Variance %`, `Variance Is Good`, `Variance Colour`, one `EVALUATE` |
| 9 | `report.md` | The variance columns, colours and icons |
| 10 | `sql/monthly_revenue.sql` | Revenue by month start, written to `monthly_revenue.csv` |
| 10 | `measures/forecast.dax` | `Revenue LY`, `Revenue YoY %`, one `EVALUATE` |
| 10 | `excel/forecast.md` | The formulas, the six-month table, the comparison, your choice |
| 10 | `report.md` | The Forecast page |
| 11 | `measures/whatif.dax` | `Product Sales`, `Price Effect`, `Gross Profit After Change`, `Gross Margin %`, `Gross Margin % After Change`, one `EVALUATE` |
| 11 | `model.md`, `report.md` | The `Price Change` table and the What-if page |
| 12 | `sql/reconcile_pnl.sql`, `late_lines.sql`, `reversals.sql` | The reconciliation and the two month-end checks |
| 12 | `tests/reconcile.dax` | `Actual` by account group and financial year |

## What you still do yourself

Everything a task grades: the project in Power BI Desktop (switches, parameter, types, relationships, date table, calculated columns, pages, conditional formatting, the forecast line, the what-if parameter), every line of M, DAX and SQL, `excel/forecast.xlsx`, and every answer in `model.md`, `report.md`, `excel/forecast.md`, `evidence.md` and `NOTES.md`. Every number must match your own data and the second way you checked it.
