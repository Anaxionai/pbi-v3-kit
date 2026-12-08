# SalesDesk Guided starter (P1)

A half-built `salesdesk/` folder for Guided students: the Markdown files the SalesDesk tasks fill in, with their headings and table headers, and a workbook with no data that already has the sheets and labels several tasks ask you to type.
It holds **no data, no formulas and no answers**. You import the exports, write every formula, query and PivotTable, and fill every table with your own numbers.

## Copy it in (task 9, step 1)

In Git Bash, inside task 9's folder:

```bash
cp -r ~/pbi-kit/starters/p01-salesdesk salesdesk
mkdir -p ~/pbi-data/salesdesk
mv -n salesdesk/salesdesk.xlsx ~/pbi-data/salesdesk/
ls salesdesk
```

The workbook lives in `~/pbi-data/salesdesk/`, beside your exports and outside your repository, as the briefs say. `mv -n` never overwrites a workbook that is already there. `ls salesdesk` must not list `salesdesk.xlsx`: a workbook is never committed.

This file comes along as `salesdesk/STARTER.md`; delete it when you no longer need it. From task 10 on, copy your own `salesdesk/` folder forward as each brief says. Never copy the starter again.

## What is included

| Path | What it is |
|---|---|
| `salesdesk.xlsx` | Move it to `~/pbi-data/salesdesk/` (above). Sheets: `Notes` (every column you add to `Raw`, with its task, and every sheet the workbook gets), `Settings`, `Checks`, `Top10`, `Customer`, `Plan`. Cell notes mark where your work goes |
| `problems.md` | Task 9's table header: `Column | Problem | Example value | Rows | How I counted` |
| `formulas.md` | One section per task that writes formulas (9 to 14, 24 to 26), each with the header `Column or cell | First cell | Formula | What it does` |
| `pivots.md` | Task 21's four PivotTables, with Rows, Columns, Values and Filters to fill in |
| `dashboard.md` | Task 25's sections: question, KPIs, charts, slicers, slicer test, screenshot |
| `plan.md` | Task 26's sections: inputs, Goal Seek, data table, recommended target |
| `queries/`, `sample/`, `docs/screenshots/` | Empty folders for your `.pq` files (tasks 22, 23), your 200-row samples (tasks 10 to 12, 22) and your screenshots (tasks 25, 27) |

`evidence.md`, `NOTES.md`, `AI_LOG.md` and `EXPLAIN.md` are not here: they sit in each task's own folder, next to `salesdesk/`, and you start them fresh in each task. `README.md` is yours to write in task 27.

## Open it, and the steps the starter has done for you

Open the workbook from Git Bash with `start ~/pbi-data/salesdesk/salesdesk.xlsx`, or with File > Open in Excel.

| Task and step | With the starter |
|---|---|
| 9, step 5 | Do not create a new workbook: open this one. Data > From Text/CSV, choose March's file, set Do not detect data types, and Load. Excel puts the table on a new sheet: rename the sheet `Raw`, and in Table Design rename the table `Raw` (step 6). Keep the `Notes` sheet beside it |
| 13, step 1 | The `Checks` sheet has its labels: Rows to No-customer lines in A2:A6, and Mine, Control, Difference, Check in B1:E1. Start at step 2 |
| 14, step 1 | `Settings` has `TopN` in A1 and `10` in B1, and B1 is named `TopN`. The `Top10` and `Customer` sheets exist with column labels. Start at step 2 |
| 22, step 7 | `DataFolder` is **not** a cell. You create it as a Power Query text parameter (Home > Manage Parameters). There is no `DataFolder` cell in this workbook on purpose: a path read from a cell stops the refresh with Formula.Firewall |
| 24, step 9 | Settings!B2 is already named `MinBase` and is empty. Type your own value there |
| 26, step 1 | `Plan` has its labels in A1:A9. Type the formula in B1 and name B1 `LatestMonth` yourself |

## Every TODO

| Task | Where | What you write |
|---|---|---|
| 9 | `problems.md`; `formulas.md` (Counting problems) | Your problem list and your counting formulas |
| 10 | `formulas.md` (Cleaning); `sample/clean-march.csv` | The seven cleaning columns and their checks; your first sample |
| 11 | `formulas.md` (Lookups); `sample/clean-march.csv` | Category, CountryName and Region; three more sample columns |
| 12 | `formulas.md` (Flags); `sample/clean-march.csv` | The four flags; four more sample columns |
| 13 | `Checks` sheet (cell note on B2); `formulas.md` (Checks) | Your numbers beside the control totals |
| 14 | `Top10` and `Customer` sheets (cell notes on A2); `formulas.md` (Live lists) | The live top ten and the customer lookup |
| 21 | `pivots.md` | The four PivotTables on `Raw` |
| 22 | `queries/*.pq`; `sample/pq-march.csv` | The M code of each query, pasted from the Advanced Editor |
| 23 | `queries/TransformSampleFile.pq` (and every `.pq` you change) | Your rename step for April's column |
| 24 | Settings!B2 (cell note); `formulas.md` (Growth) | `MinBase`, the share, Change, Growth and Check |
| 25 | `dashboard.md`; `formulas.md` (KPIs) | The dashboard as text and the KPI formulas |
| 26 | `Plan` sheet (cell note on B1); `plan.md`; `formulas.md` (Plan) | The inputs, Goal Seek, the data table and your target |
| 27 | `README.md` (not in the starter) | Monthly run steps, the data credit, May's checks, the demo link |

`queries/` holds no stub files on purpose: each `.pq` file must be the M code you paste from the Advanced Editor, and an empty stub would look like a query you never wrote. Task 8's `practice/answers.md` sits in task 8's own folder.

## Which Excel

The briefs need **Excel 2021 or later** (Microsoft 365 or Excel 2024 recommended). The starter workbook itself holds no formulas, so it opens in any Excel from 2016 on.

- **Excel 2021**: every task works. `TEXTSPLIT` (an accepted extra in task 10) and `LAMBDA` (Stretch 1) are Microsoft 365 and Excel 2024 only: use Text to Columns and a helper column instead, as the briefs say.
- **Excel 2016 or 2019**: follow the `Older Excel (2016 or 2019):` Stuck lines: `INDEX` with `MATCH` for `XLOOKUP` (task 11), a PivotTable and AutoFilter for the live lists (task 14), a PivotTable for counting orders (task 26). Tell your mentor in week 1.

## What you still do yourself

Import the data, write every formula, build every PivotTable, the Power Query steps, the dashboard and the plan, and fill every Markdown table with your own numbers. Every total must match your own `control-totals.csv`.
