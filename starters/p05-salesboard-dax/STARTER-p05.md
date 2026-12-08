# SalesBoard DAX Guided starter (P5)

An **add-on** for your own `salesboard/` folder from P4. It adds the new P5 files at their places: four measure files, the two test files and four SQL checks, each with its header and a `TODO` line that names the task. It replaces none of your files.

It holds **no data, no Power BI project and no answers**. You still write every measure, every query, the calculation group and every SQL check, and paste every result into `evidence.md`.

## Copy it in (task 8)

First copy your own `salesboard/` folder forward with the `tar` line in task 8. Then, in Git Bash, inside task 8's folder:

```bash
cp -rn ~/pbi-kit/starters/p05-salesboard-dax/. salesboard/
```

`-n` never overwrites a file you have, and `/.` copies the starter's contents into your folder. This note arrives as `salesboard/STARTER-p05.md`; delete it when you no longer need it. From task 9 on, copy your own `salesboard/` folder forward as each brief says. Never copy the starter again: it would bring back empty files.

## What is included

| Path | What it is |
|---|---|
| `measures/filters.dax` | Task 8: `Gross Revenue`, `Cancelled Revenue`, `Revenue UK` and the three filters to test them under |
| `measures/shares.dax` | Task 9: the two shares, `Country Rank` and the three queries |
| `measures/calc-group.dax` | Task 12: one comment block per calculation item (name, ordinal) and the test query |
| `measures/ai_measures.dax` | Task 14: `// As given` and `// Fixed` |
| `tests/measures.dax` | Task 13: tests 1 to 4 with the columns each returns |
| `tests/measures.sql` | Task 13: the SQL for tests 1 to 3 |
| `sql/check_filtered_measures.sql`, `check_shares.sql`, `check_time.sql`, `check_rolling.sql` | Tasks 8 to 11: the T-SQL checks with `-- What:` and `-- Task:` lines and no statement |

`measures/time.dax` is not in the starter: you have it from P4 (`Revenue by Ship Date`), and P5 adds to it. The lines to add are below. `evidence.md`, `NOTES.md`, `AI_LOG.md` and `EXPLAIN.md` sit in each task's folder, next to `salesboard/`, as the briefs say.

## Lines to add to your own files

**`measures/time.dax`** (tasks 10 to 12). Paste these lines under the header, before your `DEFINE`, and replace each `TODO` with your measure inside the one `DEFINE` block:

```text
// P5 time measures (display folder Time), proved by sql/check_time.sql and sql/check_rolling.sql.
// TODO(task 10): Revenue YTD with DATESYTD, year ending 31 March ("3-31", or "31-3" if your locale reads day first).
// TODO(task 10): Last Sale Date and First Sale Date over ALL ( Sales ).
// TODO(task 10): Revenue LY, fair: capped at EDATE ( [Last Sale Date], -12 ).
// TODO(task 10): Revenue YTD LY, and Revenue YoY % with DIVIDE, blank where last year starts before the first sale.
// TODO(task 10): EVALUATE by 'Date'[year] and 'Date'[month], then by 'Date'[fiscal_year].
// TODO(task 11): Revenue R12M and Revenue 3M Avg, blank until the window holds enough history.
// TODO(task 11): EVALUATE both by 'Date'[year] and 'Date'[month].
// TODO(task 12): delete Revenue YTD LY, Revenue R12M and Revenue 3M Avg; rewrite Revenue YTD,
//   Revenue LY and Revenue YoY % as one-line CALCULATE calls on their calculation item.
```

Keep `Revenue by Ship Date` from P4 as it is.

**`model.md`** (task 12). Add at the end:

```markdown
## Calculation group

<!-- TODO(task 12): the Time Intelligence table, its column Time Calculation and its seven items; say that Discourage implicit measures is now on. -->
```

**`README.md`** (task 15, the wrap-up). Add a section with this heading; the brief says what goes in it:

```markdown
## Measures (P5)
```

## Open and run it

- **DAX files:** open DAX query view in Power BI Desktop, paste the whole file, select **Run**, then **Update model with changes** to keep the measures. A file that holds only comments runs nothing yet: Desktop may say the query is empty.
- **SQL files:** from the task folder, `sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/<file>.sql -W -s "|"` (for the tests: `-i salesboard/tests/measures.sql`). In Git Bash the backslash is typed twice. Each file reads the P3 `report` views.

## Every TODO

| Task | Files |
|---|---|
| 8 | `measures/filters.dax`, `sql/check_filtered_measures.sql` |
| 9 | `measures/shares.dax`, `sql/check_shares.sql` |
| 10 | the task 10 lines in your `measures/time.dax` (above), `sql/check_time.sql` |
| 11 | the task 11 lines in your `measures/time.dax`, `sql/check_rolling.sql` |
| 12 | `measures/calc-group.dax`, the task 12 line in `measures/time.dax`, `model.md` `## Calculation group` |
| 13 | `tests/measures.dax`, `tests/measures.sql` |
| 14 | `measures/ai_measures.dax` |
| 15 | none: `README.md` is yours (the heading above) |

Task 7, the concept check, has no file here: it is `concept-check.md` in its own task folder.

## What you still do yourself

Everything a task grades: every measure and its display folder, the calculation group in Model view, every `EVALUATE`, every line of SQL, the match of each DAX result with your SQL, `NOTES.md`, `AI_LOG.md`, `EXPLAIN.md` and every number in `evidence.md`. Every number must match your own warehouse and your own SQL.
