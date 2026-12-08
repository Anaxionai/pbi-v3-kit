# SalesBoard at scale Guided starter (P13)

An **add-on** for your own `salesboard/` folder from P11. Everything it adds is in a new folder, `salesboard/scale/`: the four log files with their headings and tables, the four query stubs, the test query stubs, the measure files and the Tabular Editor script stub, each with a `TODO` line that names the task. It replaces none of your files.

It holds **no data, no Power BI project and no answers**. You still generate your data, make the scale copy, write every query, test, rewrite and script, and measure every size and time.

## Copy it in (task 7)

First copy your own `salesboard/` folder forward with the `tar` line in task 7. Then, in Git Bash, inside task 7's folder:

```bash
cp -rn ~/pbi-kit/starters/p13-salesboard-scale/. salesboard/
```

`-n` never overwrites a file you have, and `/.` copies the starter's contents into your folder. This note arrives as `salesboard/STARTER-p13.md`. From task 8 on, copy your own `salesboard/` folder forward as each brief says: its `tar` line leaves the kit's notes, P6's `wireframe.md` and `usability.md` (and, from task 11, `scale/slow/`) behind, so AxReview's reading budget reaches your P13 files. Read this note again in `~/pbi-kit/starters/p13-salesboard-scale/`. Never copy the starter again: it would bring back empty files.

## What is included

| Path | What it is |
|---|---|
| `scale/baseline.md` | Task 7: `## Data`, `## Check`, `## Model size` (a table), `## Baseline results` |
| `scale/queries/Sales.pq`, `Date.pq`, `Product.pq`, `Customer.pq` | Task 7 (and task 8 for `Sales`): the parameter, the file names and the steps as comments, no M |
| `scale/tests/baseline.dax` | Task 7: the yearly baseline query |
| `scale/size-log.md` | Task 8: the column review, the changes table, final columns and summary |
| `scale/tests/same-results.dax`, `same-results.sql` | Task 9: the two DAX queries and the same two in DuckDB |
| `scale/measures/speed-test.dax` | Task 10: the three Speed test measures **as task 10 gives them** (they are slow on purpose; they are not answers), and the EVALUATE to write |
| `scale/timings.md` | Tasks 10 and 11: the Performance Analyzer and Server Timings tables, `## Diagnosis`, `## Rewrites` |
| `scale/slow/README.md` | Task 10: where the five copied queries go (`visual-1.dax` to `visual-5.dax`) |
| `scale/tests/rewrite.dax` | Task 11: the side-by-side shape for your rewrites |
| `scale/measures/aggregation.dax`, `scale/tests/aggregation.dax`, `scale/aggregation.md` | Task 12 |
| `scale/te-script.csx`, `scale/te-change.md` | Task 13: the script's shape without its property line, and the four review headings |

Not in the starter: the scale project (you make `scale/SalesBoardScale.pbip` with File > Save as in task 7), any data (the generator writes it to `~/pbi-data/salesboard-scale/`), and the task-folder files `evidence.md`, `AI_LOG.md` and `EXPLAIN.md`. Your P4 to P11 project and files stay as they are: P13 changes only the copy and `scale/`.

## Lines to add to your own files

**`README.md`** (task 14, the wrap-up). Add a section with this heading; the brief says what goes in it:

```markdown
## At scale (P13)
```

## Open and run it

- **DAX files:** open DAX query view in `scale/SalesBoardScale.pbip`, paste the whole file and select **Run**. A file that holds only comments runs nothing yet. `measures/*.dax`: after the run, **Update model with changes** keeps the measures.
- **The SQL file:** from the task folder, `duckdb -markdown -c ".read salesboard/scale/tests/same-results.sql"`.
- **The `.pq` files:** text evidence. Build the query in Power Query, then paste its M from Advanced Editor over the comments.
- **`te-script.csx`:** run it in Tabular Editor 2 (External tools), never from Git Bash. Copy it into `te-change.md` too: AxReview reads the Markdown, not the `.csx`.

## Every TODO

| Task | Files |
|---|---|
| 7 | `scale/baseline.md`, `scale/queries/*.pq` (the sources), `scale/tests/baseline.dax` |
| 8 | `scale/size-log.md`, `scale/queries/Sales.pq` (the shrink steps) |
| 9 | `scale/tests/same-results.dax`, `scale/tests/same-results.sql` |
| 10 | `scale/measures/speed-test.dax` (the EVALUATE), `scale/timings.md` (three sections), `scale/slow/README.md` |
| 11 | `scale/tests/rewrite.dax`, `scale/timings.md` `## Rewrites`, `scale/measures/speed-test.dax` (the rewrites) |
| 12 | `scale/measures/aggregation.dax`, `scale/tests/aggregation.dax`, `scale/aggregation.md` |
| 13 | `scale/te-script.csx`, `scale/te-change.md`, one row in `scale/size-log.md` |
| 14 | none: `README.md` is yours (the heading above) |

Tasks 1 to 5 are learn cards and task 6 is the concept check: none has a file here.

## What you still do yourself

Everything a task grades: the data, the scale copy and its queries; every size, time and check; every shrink decision and its reason; every test query and its SQL; the five slowest visuals and their diagnosis; the rewrites; the aggregation table and the hits; the script and its review; and every number in `evidence.md`. Your totals are your own: they must match your own generator's `OK:` line to the penny.
