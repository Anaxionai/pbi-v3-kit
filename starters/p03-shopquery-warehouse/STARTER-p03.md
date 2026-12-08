# ShopQuery warehouse Guided starter (P3)

An **add-on** for your own `shopquery/` folder from P2. It adds the `warehouse/` folder (every T-SQL file of P3 with its header and a `TODO` where your SQL goes), the headings of `warehouse/model.md`, and P3's two DuckDB files in `sql/`. It replaces none of your files.

It holds **no data, no database and no answers**. The files SQL Server loads stay in `~/pbi-data/shopquery/` (`sales.csv`, `customer_changes.csv`) and in the kit (`~/pbi-kit/data/salesdesk/`, `~/pbi-kit/data/holidays/`), outside your repository.

## Copy it in (task 7)

First copy your own `shopquery/` folder forward, as task 7 says. Then, in Git Bash, inside task 7's folder:

```bash
cp -rn ~/pbi-kit/starters/p03-shopquery-warehouse/. shopquery/
```

`-n` never overwrites a file you have, and `/.` copies the starter's contents into your folder. This note arrives as `shopquery/STARTER-p03.md`, so it never meets P2's `STARTER.md` if you kept that one; delete either when you no longer need it. From task 8 on, copy your own `shopquery/` folder forward as each brief says. Never copy the starter again: it would bring back empty files.

## What is included

| Path | What it is |
|---|---|
| `warehouse/01_create_database.sql` to `11_report_views.sql` | The eleven warehouse files in run order, each with what it builds, its task, the command to run it and a `TODO` per statement |
| `warehouse/queries/check_dimensions.sql`, `classify_changes.sql`, `one_customer.sql`, `check_report.sql` | The four question and check files |
| `warehouse/tests/moves_twice.sql` | The AI-move test: `BEGIN TRANSACTION;`, a place for the AI's SQL, `ROLLBACK TRANSACTION;` |
| `warehouse/model.md` | The headings tasks 8, 12 and 13 fill, with empty Mermaid blocks |
| `sql/export_sales.sql`, `sql/reconcile_raw.sql` | The two DuckDB files P3 adds to P2's `sql/` folder |

## Run it

Run every file from inside `shopquery/`. `01` runs without `-d`, because the database does not exist yet:

```bash
sqlcmd -S localhost\\SQLEXPRESS -E -i warehouse/01_create_database.sql
sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/02_stage.sql
```

Every other `warehouse/` file runs like `02`, or in SSMS with F5. In Git Bash the backslash in `localhost\\SQLEXPRESS` is typed twice. A certificate error means `-C` after `-E` (kit setup, Step 18).

`03_load_stage.sql` needs Windows paths with single backslashes. Its header lists the three `cygpath -w` commands that print yours.

The rebuild order, once every file is written: `sql/export_sales.sql` in DuckDB, `make_changes.py`, then `01`, `02`, `03`, `04`, `05`, `06`, `09`, `07`, `08`, `11`. Each dimension file drops `dw.fact_sales` first, so `07` always runs after them.

A file that holds only comments runs and does nothing. That is how it ships.

## Every TODO

| Task | Files |
|---|---|
| 7 | `warehouse/01_create_database.sql`, `02_stage.sql`, `03_load_stage.sql`, `sql/export_sales.sql` |
| 8 | `warehouse/model.md`: `## Normalised model`, `## Star schema`, `## Grain`, `## Measures`, `## Decisions`, `### Lost country` |
| 9 | `warehouse/04_dim_date.sql`, `05_dim_product.sql`, `06_dim_customer.sql`, `queries/check_dimensions.sql` |
| 10 | `warehouse/07_fact_sales.sql`, `08_reconcile.sql`, `sql/reconcile_raw.sql` |
| 11 | `warehouse/09_scd2_customer.sql`, `queries/classify_changes.sql`, `queries/one_customer.sql`, `tests/moves_twice.sql`; and the task 11 lines in `03_load_stage.sql`, `06_dim_customer.sql` and `07_fact_sales.sql` |
| 12 | `warehouse/10_country_then_now.sql`, `model.md` `## Two answers` |
| 13 | `warehouse/11_report_views.sql`, `queries/check_report.sql`, the task 13 line in `04_dim_date.sql`, `model.md` `## For Power BI` |
| 14 | `README.md` (yours, from P2): see below |

## Lines to add to your own files

The starter never touches `shopquery/README.md`. In task 14 you add these sections below your P2 sections (keep those):

```markdown
## Warehouse (P3)

## Rebuild

## Check

## Screenshots

## Demo
```

`## Warehouse (P3)` also gets the data credit from the kit's `data/retail/README.md`.

## What you still do yourself

Every statement, every query and every Mermaid diagram, every answer in `model.md`, and every number in `evidence.md`, `AI_LOG.md` and `EXPLAIN.md` (those three sit in each task's own folder, next to `shopquery/`). The SQL Server install, the database and the loads run on your laptop. Every number must match your own warehouse and the second way you checked it.
