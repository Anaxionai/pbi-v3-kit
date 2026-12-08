# SalesBoard Guided starter (P4)

A half-built `salesboard/` folder for Guided students: the folders, one file for every query, measure, DAX test and SQL check the P4 tasks ask for, each with its header and a `TODO` line that names the task, and the headings of `model.md` and `report.md`.

It holds **no data, no `.pbix`, no Power BI project and no answers**. You still make the report in Power BI Desktop, write every line of M, DAX and SQL, and fill every heading. Data stays in `~/pbi-data/salesboard/` and the warehouse in SQL Server, outside your repository.

## Copy it in (task 8)

Task 8 step 1 creates `salesboard/`. Instead, in Git Bash, inside task 8's folder:

```bash
cp -r ~/pbi-kit/starters/p04-salesboard salesboard
```

This file comes with it as `salesboard/STARTER.md`; delete it when you no longer need it. Then follow task 8 from step 1's second sentence (open Power BI Desktop). Save the file as `salesboard/SalesBoard.pbix` (step 8): the course repository's `.gitignore` keeps it out of Git. In task 14 you save the project as `salesboard/SalesBoard.pbip`; Desktop then adds `SalesBoard.Report/`, `SalesBoard.SemanticModel/` and its own `salesboard/.gitignore` beside these files.

From task 9 on, copy your own `salesboard/` folder forward with the `tar` line in each brief. Never copy the starter again: it would bring back empty files.

## What is included

| Path | What it is |
|---|---|
| `queries/*.pq` (15 files) | One file per Power Query query: its name in Power BI, what it reads, what it must end with. You paste the M from Advanced Editor |
| `measures/base.dax`, `time.dax`, `targets.dax` | The measures of each display folder by name, what each must return, and the `EVALUATE` to write |
| `tests/year_totals.dax`, `model_checks.dax`, `page1.dax` | The three DAX queries that check the model |
| `sql/*.sql` (13 files) | The T-SQL checks with their `-- What:` and `-- Task:` lines and no statement |
| `model.md`, `report.md` | The headings the tasks fill |
| `docs/screenshots/` | Empty (a `.gitkeep` keeps it in Git) |

`evidence.md`, `AI_LOG.md` and `EXPLAIN.md` sit in each task's folder, next to `salesboard/`, as the briefs say: they are not in the starter. `README.md` is yours to write in task 27.

## Open and run it

- **SQL files:** from the task folder, `sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/<file>.sql -W -s "|"`. In Git Bash the backslash is typed twice. Each file reads the P3 `report` views.
- **DAX files:** open DAX query view in Power BI Desktop, paste the whole file, select **Run**. Each file is one query: `DEFINE` with its measures, then `EVALUATE`.
- **M files:** copies for reading and review. Power BI Desktop never reads them; the query itself lives in the report and, from task 14, in the project.

## Every TODO

| Task | Files |
|---|---|
| 8 | `queries/sales.pq`, `date.pq`, `product.pq`, `customer.pq`; `sql/row_counts.sql`; `model.md` `## Settings`, `## Tables` |
| 9 | `queries/folding-test.pq`, `sql/check_folding.sql` |
| 10 | `queries/datafolder.pq`, `month-sample.pq` |
| 11 | `queries/targets.pq`, `month-returns.pq`, `month-orders.pq` |
| 12 | `queries/fnreadmonth.pq`, `monthly-files.pq`, `monthly-check.pq` |
| 13 | `queries/holidays.pq`, the task 13 line in `date.pq`, `model.md` `## Date table source` |
| 14 | `model.md` `## Project` |
| 20 | `sql/check_customer_count.sql`, `model.md` `## Relationships`, `## Filter path` |
| 21 | `sql/check_dates.sql`, `check_year_totals.sql`, `tests/year_totals.dax`, `model.md` `## Date table` |
| 22 | `measures/time.dax`, `sql/check_ship_month.sql`, the task 22 line in `model.md` `## Relationships`, `## Two dates` |
| 23 | `measures/targets.dax` (`Target`), `sql/targets_monthly.sql`, `check_targets.sql`, `queries/country.pq`, `model.md` `## Targets` |
| 24 | `measures/base.dax`, `sql/check_revenue.sql`, `check_units.sql`, `check_orders.sql`, `check_customers.sql`, the task 24 lines in `queries/sales.pq` and `measures/time.dax` |
| 25 | `tests/model_checks.dax`, the format and folder comments in `measures/*.dax`, `model.md` `## Hidden columns`, `## Formats and folders` |
| 26 | `measures/targets.dax` (`Revenue vs Target`), `tests/page1.dax`, `sql/check_page1.sql`, `report.md` |
| 27 | none: `README.md` is yours (below) |

Task 14's project files are made by Desktop, and its evidence goes in `evidence.md`: the only starter file it touches is `model.md`.

## What you still do yourself

Everything a task grades: the report in Power BI Desktop (options, connection, every query step, the parameter, the function, relationships, the marked date table, formats, folders, the page), every line of M, DAX and SQL, every answer in `model.md` and `report.md`, and every number in `evidence.md`. In task 27 you write `salesboard/README.md`; these headings fit the brief:

```markdown
# SalesBoard
## What it answers
## Tables
## Measures and their checks
## Open and refresh
## Screenshots
## Demo
## Data credits
```

Every number must match your own warehouse, your own targets and the second way you checked it.
