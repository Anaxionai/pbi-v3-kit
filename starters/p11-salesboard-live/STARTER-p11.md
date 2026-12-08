# SalesBoard live Guided starter (P11)

An **add-on** for your own `salesboard/` folder from P6. It adds the new P11 files at their places: the five Markdown files with their headings and table headers, two measure files, one SQL check and the M stub of the web query, each with a `TODO` line that names the task. It replaces none of your files.

It holds **no data, no Power BI project and no answers**. You still write every role, every measure, the web query, the SQL check and every section, and you do every step in the service.

## Copy it in (task 8)

First copy your own `salesboard/` folder forward with the `tar` line in task 8. Then, in Git Bash, inside task 8's folder:

```bash
cp -rn ~/pbi-kit/starters/p11-salesboard-live/. salesboard/
```

`-n` never overwrites a file you have, and `/.` copies the starter's contents into your folder. This note arrives as `salesboard/STARTER-p11.md`; delete it when you no longer need it. From task 9 on, copy your own `salesboard/` folder forward as each brief says. Never copy the starter again: it would bring back empty files.

## What is included

| Path | What it is |
|---|---|
| `runbook.md` | Task 8 (`## Accounts`) and task 15: the six headings |
| `refresh.md` | Task 9 (sources), task 11 (`## Policy`), task 12 (schedule, break, error, proof table, fix) |
| `rls.md` | Task 10: the test table for the four identities and the six other headings |
| `measures/security.dax` | Task 10: `Signed In As` |
| `sql/check_rls.sql` | Task 10: the T-SQL check with `-- What:` and `-- Task:` lines and no statement |
| `queries/live-monthly-files.pq` | Task 11: the seven steps of `Monthly Files` as comments, no M |
| `measures/live.dax` | Task 11: `Lines`, `Amount`, `Last Loaded` and the query by file |
| `app.md` | Task 13: the licence and audience tables and three headings |
| `dictionary.md` | Task 15: the measure, column and table tables, an empty Mermaid block and three headings |

Not in the starter, on purpose:

- **`managers.csv`.** Task 10 step 1 copies it from `~/pbi-kit/data/salesboard/managers.csv` and puts your directory in it with `sed`. The `Managers` table needs no loader file: you load it with Home > Enter data.
- **The second model.** You make `SalesBoardLive.pbip` yourself in task 11, step 1. No starter holds a Power BI project.
- **Task-folder files.** `evidence.md`, `review.md` (task 14), `AI_LOG.md` and `EXPLAIN.md` sit in each task's folder, next to `salesboard/`, as the briefs say.

## Lines to add to your own files

**`measures/base.dax`** (task 14). You change `Average Order Value`'s format in Desktop on your branch; then change its comment line to match:

```text
    -- Format: £#,0.0 | Folder: Base
```

Leave the measure itself as it is. TODO(task 14): the rest of task 14 is Git and GitHub work and `review.md` in the task folder.

**`README.md`** (task 16, the wrap-up). Add a section with this heading; the brief says what goes in it:

```markdown
## Live (P11)
```

## Open and run it

- **DAX files:** `measures/security.dax` runs in `SalesBoard.pbip`; `measures/live.dax` runs in `SalesBoardLive.pbip`. Open DAX query view, paste the whole file, select **Run**, then **Update model with changes** to keep the measures. A file that holds only comments runs nothing yet.
- **SQL file:** from the task folder, `sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_rls.sql -W -s "|"`. In Git Bash the backslash is typed twice; add `-C` after `-E` if `sqlcmd` reports a certificate error.
- **The `.pq` file:** it is text evidence. Build the query in Power Query (Transform data), then paste its M from Advanced Editor over the comments.

## Every TODO

| Task | Files |
|---|---|
| 8 | `runbook.md` `## Accounts` |
| 9 | `refresh.md` `## SalesBoard sources`, `## Why SalesBoard cannot refresh` |
| 10 | `rls.md` (every section), `measures/security.dax`, `sql/check_rls.sql` |
| 11 | `queries/live-monthly-files.pq`, `measures/live.dax`, `refresh.md` `## Policy` |
| 12 | `refresh.md` from `## Schedule` to `## If it fails again` |
| 13 | `app.md` (every section) |
| 14 | the comment line in your `measures/base.dax` (above); `review.md` is in the task folder |
| 15 | `dictionary.md` (every section), `runbook.md` from `## Deploy` to `## Owners` |
| 16 | none: `README.md` is yours (the heading above) |

Tasks 1 to 6 are learn cards and task 7 is the concept check: none has a file here.

## What you still do yourself

Everything a task grades: your directory, users and trial; both roles and every test; the web query, its parameters and the incremental refresh policy; the schedule, the break, the proof and the fix; the app and its audiences; the pull request; the dictionary and the runbook; every line of SQL and DAX; and every number in `evidence.md`. Your revenue numbers must match your own warehouse and your own `check_rls.sql`.

Desktop-only route: every heading still applies. Where a brief's `Desktop-only route:` line skips a service step, write in that section what you did in Desktop instead.
