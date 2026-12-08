# ChurnWatch Guided starter (P10)

A half-built `churnwatch/` folder for Guided students: every SQL file with its header, one file per Power Query query, the measure file, the Markdown files with their headings, and a Python project in `python/` with stub functions and skipped tests.

It holds **no data, no Power BI project and no answers**. You still write every query, measure, function and test, build the pages in Power BI Desktop, and fill every heading.

## Copy it in (task 7)

In Git Bash, inside task 7's folder:

```bash
cp -r ~/pbi-kit/starters/p10-churnwatch churnwatch
```

This file comes with it as `churnwatch/STARTER.md`; delete it when you no longer need it. From task 8 on, copy your own `churnwatch/` folder forward with the `tar` line in each brief. In task 8, save the Power BI project as `churnwatch/ChurnWatch.pbip` into this folder.

## What is included

| Path | What it is |
|---|---|
| `sql/01_logo_churn.sql` … `06_small_groups.sql` | DuckDB files with `-- What:` and `-- Task:` lines, the files they read and the definitions, and no statement |
| `definitions.md` | The three definition cards (Formula, Grain, Filter, Trap) and `## Our choice` |
| `queries/*.pq` | One file per Power Query query (`DataFolder`, `Customers`, `Plans`, `Subscriptions`, `Usage`, `Tickets`, `Segments`): what it must end with. You paste the M from Advanced Editor |
| `measures/churn.dax` | The five measures by name, what each must count, and the `EVALUATE` to write |
| `model.md`, `report.md`, `segments.md`, `privacy.md`, `MEMO.md` | The headings the tasks fill |
| `python/pyproject.toml`, `uv.lock`, `.python-version` | A uv project on Python 3.12 with pandas, scikit-learn, pytest and ruff at the kit's versions |
| `python/drivers.py` | The `# %%` cells of tasks 9 and 12, with their headings |
| `python/segments.py` | `build_features` and `assign_segment` as stubs, and the `__main__` block that writes `segments.csv` |
| `python/tests/test_segments.py` | Two skipped tests and four hand-made customers to fill |
| `docs/screenshots/` | Empty (a `.gitkeep` keeps it in Git) |

`evidence.md`, `NOTES.md` and `AI_LOG.md` sit in each task's folder, next to `churnwatch/`. `README.md` is written in the wrap-up (task 14).

## Open and run it

- **DuckDB files:** from the task folder, `duckdb -markdown -f churnwatch/sql/<file>.sql`. Every file reads `~/pbi-data/churnwatch/`.
- **Python:** in `churnwatch/python/`, run `uv sync` once (and after each copy-forward), then `uv run pytest` and `uv run python segments.py`. Task 9 step 6 says to run `uv init --bare`: skip it, `pyproject.toml` is here. `uv add pandas`, `uv add scikit-learn` and `uv add --dev pytest` change nothing: they are already in.
- **DAX file:** paste it into DAX query view in Power BI Desktop and select **Run**.

As shipped, `uv run pytest` reports 2 skipped tests and passes, and `uv run ruff check` is clean. `segments.py` stops with `NotImplementedError` until you write it. If Smart App Control blocks `pytest.exe`, run `uv run python -m pytest`.

## Every TODO

| Task | File | What you write |
|---|---|---|
| 7 | `sql/01_logo_churn.sql`, `02_revenue_churn.sql`, `03_inactivity.sql` | The three definitions, month by month |
| 7 | `definitions.md` | Three cards with your numbers, and `## Our choice` |
| 8 | `queries/data-folder.pq`, `customers.pq`, `plans.pq`, `subscriptions.pq`, `usage.pq` | The M of the first five queries |
| 8 | `measures/churn.dax` | `Subscribed at Start`, `Churned Customers`, `Churn Rate`, `Cohort Retention %` and the `EVALUATE` |
| 8 | `sql/04_cohort_check.sql` | The January 2026 cohort, months 0 to 6 |
| 8 | `model.md`, `report.md` | Tables, diagram, relationships, `Signup Month`, `Months Since Signup`; the Overview page |
| 9 | `queries/tickets.pq`, `model.md` | `Tickets`; the columns `Churned`, `Tickets`, `Plan` |
| 9 | `python/drivers.py` | One row per customer, the churn and ticket cells, the held-fixed `groupby`, the AI-move tests |
| 9 | `report.md` | The Drivers page |
| 10 | `sql/05_churn_drop.sql`, `report.md` | Ended subscriptions and payments by status around the drop; the Drop page |
| 11 | `python/segments.py` | `build_features`, `assign_segment`, the `__main__` block |
| 11 | `python/tests/test_segments.py` | Four edge customers and the asserts; remove the skip marks |
| 11 | `queries/segments.pq`, `customers.pq`, `measures/churn.dax` | `Segments`, the merge, `Customer Churn %` |
| 11 | `segments.md`, `model.md`, `report.md` | The segments, the merge, the segment table |
| 12 | `sql/06_small_groups.sql`, `privacy.md` | Groups under 10; the four sections |
| 12 | `python/drivers.py` | Churn by age band, overall and within groups |
| 13 | `MEMO.md` | The memo's four sections |

## What you still do yourself

Everything a task grades: the Power BI project (parameter, queries, Date table, relationships, calculated columns, measures, pages, Key influencers, decomposition trees, the merge), every line of SQL, DAX, M and Python, every test, and every answer in the Markdown files, `evidence.md` and `NOTES.md`. Every number must match your own data and the second way you checked it.
