# ShopQuery Guided starter (P2)

A half-built `shopquery/` folder for Guided students: a working DuckDB loader, three solved queries to copy the style from, and every other SQL file of P2 with its question as a header and a `TODO` where your query goes.
It holds **no data and no database**. The orders file is MAP's `~/pbi-data/retail/online_retail_II.csv`; the database is `~/pbi-data/shopquery/shop.duckdb`; your web events go to `~/pbi-data/shopquery/web_events.csv`. All three stay outside your repository.

## Copy it in (task 7)

In Git Bash, inside task 7's folder:

```bash
cp -r ~/pbi-kit/starters/p02-shopquery shopquery
```

This file comes along as `shopquery/STARTER.md`; delete it when you no longer need it. From task 8 on, copy your own `shopquery/` folder forward as each brief says. Never copy the starter again.

## What is included

| Path | What it is |
|---|---|
| `.gitignore` | `data/` and DuckDB files stay out of Git |
| `sql/01_create.sql`, `sql/02_load.sql` | **The loader, done:** the typed `orders_raw` table with its key, and the load from `~/pbi-data/retail/online_retail_II.csv` with a line count |
| `sql/03_checks.sql` | **Solved:** lines and dates per worksheet, and the overlap of 1 to 9 December 2010 |
| `sql/profile/p1_cancellations.sql` | **Solved:** cancellation lines and invoices |
| `sql/questions/q01_revenue_by_year.sql` | **Solved:** invoices and revenue per year |
| `sql/04` to `08`, `sql/profile/p2` to `p5`, `sql/questions/q02` to `q10` | One file per statement or question: what it answers, its task, the command to run it, and a `TODO` |
| `sql/tests/`, `sql/windows/`, `sql/cohort/`, `sql/funnel/`, `sql/rfm/` | The same for tasks 12, 19, 20, 21 and 22 |
| `sql/before/` | Empty: task 11 puts the old versions of three queries here |
| `docs/*.md`, `MEMO.md` | The headings each task asks for; `docs/screenshots/` is empty |

There are no star files (`sql/star/`): the star schema is P3's.

## Run it

```bash
mkdir -p ~/pbi-data/shopquery
cd shopquery
duckdb ~/pbi-data/shopquery/shop.duckdb < sql/01_create.sql
duckdb ~/pbi-data/shopquery/shop.duckdb < sql/02_load.sql
duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/03_checks.sql
```

`02_load.sql` prints `1067371`. `03_checks.sql` prints the lines per worksheet (525,461 and 541,910), then 22,523 lines and 1,088 invoices in each worksheet for 1 to 9 December 2010. Run `02_load.sql` once: a second run stops on the primary key, so run `01_create.sql` again first.
`p1_cancellations.sql` needs your `sales` table (task 7), and `q01_revenue_by_year.sql` needs your `sales_clean` view (task 8).

Checked on 26 November 2026 with DuckDB 2.0.1 on the published file: the loader gives 1,067,371 lines, `p1_cancellations.sql` gives 19,165 lines on 8,292 invoices, and `q01_revenue_by_year.sql` gives 825,685.760 (2009), 9,865,099.754 (2010) and 9,831,894.344 (2011).

## Every TODO

| Task | Files |
|---|---|
| 7 | `sql/04_sales.sql` |
| 8 | `sql/05_sales_clean.sql`, `sql/profile/p2_missing_customers.sql` to `p5_grain.sql`, `docs/profile.md` |
| 10 | `sql/06_lookups.sql`, `sql/questions/q02_top_countries.sql` to `q10_biggest_invoices.sql`, `docs/questions.md` |
| 11 | `docs/rewrites.md`, and copies of three queries in `sql/before/` |
| 12 | `sql/07_load_events.sql`, `sql/08_web_events_clean.sql`, `sql/tests/t01_unique_keys.sql` to `t05_ranges.sql`, `docs/tests.md` |
| 19 | `sql/windows/w1_monthly_revenue.sql` to `w5_days_between_orders.sql`, `docs/windows.md` |
| 20 | `sql/cohort/retention.sql`, `retention_grid.sql`, `hand_check.sql`, `edge_case.sql`, `docs/cohort.md` |
| 21 | `sql/funnel/funnel.sql`, `funnel_day.sql`, `hand_check.sql`, `docs/funnel.md` |
| 22 | `sql/rfm/rfm.sql`, `docs/rfm.md` |
| 24 | `MEMO.md` |

Not in the starter, on purpose:

- `sql/cohort/retention_ai.sql` (task 20) is the chat AI's answer, saved unchanged.
- `README.md` (task 25) is yours to write.
- Tasks 9 and 23 are practice: their `practice/` files sit in that task's own folder, not in `shopquery/`, so nothing here is for them. To start task 23's ten files and `TIMES.md` in its folder, you can run:

```bash
mkdir -p practice
for n in 01 02 03 04 05 06 07 08 09; do printf -- '-- i%s: \n' "$n" > "practice/i$n.sql"; done
printf -- '-- i10: i04 for SQL Server\n' > practice/i10_sqlserver.sql
printf '# Times\n\n| Problem | Minutes or stopped |\n|---|---|\n' > practice/TIMES.md
```

Then write each problem's question after `-- iNN: ` on line 1, as the brief asks.

## What you still do yourself

Every query with a `TODO`, every number in `evidence.md` (in each task's own folder), and every Markdown answer. Read the solved files first: one question per file, the question on line 1, keywords in capitals, one clause per line.
