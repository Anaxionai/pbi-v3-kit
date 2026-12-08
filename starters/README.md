# Guided starters

Every project has three levels. **Core** students start from an empty folder, or from their own folder copied forward. **Guided** students start from a starter in this folder. **Stretch** students do Core plus the module's Stretch goals. Your mentor tells you your level.

A starter removes the set-up that is not the point of the project: the folder layout, file names and headings, the header of each query, measure and SQL file, the Python project files and function signatures. **It never holds the answers.** Every formula, query, measure, model decision and function a task grades is yours to write, and each file shows where with a `TODO(task NN)` line, NN being the task's number in that module. A few starters also hold one or two solved files to copy the style from; their `STARTER.md` says which.

No starter holds data. Data lives on your laptop in `~/pbi-data/<product>/`, outside your repository. No starter holds a workbook with formulas, a `.pbix` or a Power BI project: you create the project yourself in P4.

## Two shapes

**A new product** (P1, P2, P4, P7, P8, P9, P10): the starter is the whole product folder. Copy it once, in the project's first build task, under the product's name:

```bash
cp -r ~/pbi-kit/starters/p04-salesboard salesboard
```

**A product that continues** (P3, P5, P6, P11, P12, P13): the starter is an **add-on** with only the new files, at their places inside the product folder you already have. It never replaces one of your files. Copy it into your own folder with `-n` (never overwrite) and the `/.` at the end of the starter's path:

```bash
cp -rn ~/pbi-kit/starters/p05-salesboard-dax/. salesboard/
```

An add-on's note is named after its project, `STARTER-pNN.md` (P3's is `STARTER-p03.md`), never `STARTER.md`, so `cp -rn` never meets the note of the starter you copied first and every note arrives. Where one of your existing files must change, the add-on's `STARTER-pNN.md` shows the lines to add and the task that adds them.

After the first task, copy your own product folder forward from task to task as the briefs say. Never copy a starter a second time: it would bring back empty stubs.

## The starters

| Starter | Project | Shape | Copy it in | What is half-done |
|---|---|---|---|---|
| [`p01-salesdesk`](p01-salesdesk/STARTER.md) | P1 SalesDesk (Excel) | new product `salesdesk/` | task 9 | The Markdown files with their headings and table headers, and a workbook with no data and no formulas that has the `Notes`, `Settings` (`TopN`, `MinBase`), `Checks`, `Top10`, `Customer` and `Plan` sheets with their labels. The workbook moves to `~/pbi-data/salesdesk/` |
| [`p02-shopquery`](p02-shopquery/STARTER.md) | P2 ShopQuery (SQL in DuckDB) | new product `shopquery/` | task 7 | The loader (`01_create.sql`, `02_load.sql`, `03_checks.sql`) and two solved queries; every other SQL file with its question and a TODO, including the data tests, cohort and funnel files; the `docs/` headings |
| [`p03-shopquery-warehouse`](p03-shopquery-warehouse/STARTER-p03.md) | P3 ShopQuery warehouse (T-SQL) | add-on to `shopquery/` | task 7 | The `warehouse/` T-SQL files as stubs |
| [`p04-salesboard`](p04-salesboard/STARTER.md) | P4 SalesBoard (Power BI) | new product `salesboard/` | task 8 | Folders, `queries/` and `measures/` stubs, SQL check headers, `model.md` headings; no project files |
| [`p05-salesboard-dax`](p05-salesboard-dax/STARTER-p05.md) | P5 SalesBoard DAX | add-on to `salesboard/` | task 8 | `measures/filters.dax`, `shares.dax`, `calc-group.dax` and `ai_measures.dax` stubs, the `tests/measures` headers and four `sql/check_*.sql` headers; the lines to add to your own `time.dax`, `model.md` and `README.md` are in its note |
| [`p06-salesboard-report`](p06-salesboard-report/STARTER-p06.md) | P6 SalesBoard report | add-on to `salesboard/` | task 8 | `wireframe.md` and `usability.md` headings, a theme JSON skeleton, and `tests/executive.dax`, `sql/check_customer.sql` and `measures/parameters.dax` stubs; the `report.md` headings, and the lines to add to your own `targets.dax`, `model.md` and `README.md`, are in its note |
| [`p07-matchstats`](p07-matchstats/STARTER.md) | P7 MatchStats (Python) | new product `matchstats/` | task 8 | `pyproject.toml`, `uv.lock`, the `# %%` analysis cells, package stubs and skipped tests |
| [`p08-splittest`](p08-splittest/STARTER.md) | P8 SplitTest (Python) | new product `splittest/` | task 7 | The Python project, `# %%` file stubs, skipped tests, `MEMO.md` headings |
| [`p09-profitview`](p09-profitview/STARTER.md) | P9 ProfitView (Power BI) | new product `profitview/` | task 7 | Folders, `queries/` and `measures/` stubs, `model.md` headings, `excel/forecast.md` |
| [`p10-churnwatch`](p10-churnwatch/STARTER.md) | P10 ChurnWatch (Power BI and Python) | new product `churnwatch/` | task 7 | Power BI text-evidence stubs and the `python/` project with stubs |
| [`p11-salesboard-live`](p11-salesboard-live/STARTER-p11.md) | P11 SalesBoard live (the service) | add-on to `salesboard/` | task 8 | `rls.md`, `refresh.md`, `app.md`, `dictionary.md`, `runbook.md` headings, and `measures/security.dax`, `measures/live.dax`, `sql/check_rls.sql` and `queries/live-monthly-files.pq` stubs. There is no `Managers` loader: task 10 copies `managers.csv` from `data/salesboard/` and loads it with Enter data. The `README.md` heading and the `base.dax` comment line are in its note |
| [`p12-profitview-fabric`](p12-profitview-fabric/STARTER-p12.md) | P12 ProfitView on Fabric | add-on to `profitview/` | task 7 | `fabric/` stubs and the Desktop-only route's `local-lake/build_layers.py` stub; the `README.md` heading is in its note |
| [`p13-salesboard-scale`](p13-salesboard-scale/STARTER-p13.md) | P13 SalesBoard at scale | add-on to `salesboard/` | task 7 | `scale/` log headings, the four star queries, test and measure stubs, and the Tabular Editor script stub; the `README.md` heading is in its note |

Each starter's note (`STARTER.md` for a new product, `STARTER-pNN.md` for an add-on) says what is included, the exact copy command, how to open or run it, and lists every TODO with its task. Python starters work as shipped: `uv sync`, then `uv run pytest` (the tests for code you have not written yet are skipped) and `uv run ruff check`.
