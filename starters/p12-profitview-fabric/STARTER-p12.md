# ProfitView on Fabric Guided starter (P12)

An **add-on** for your own `profitview/` folder from P9. It adds the new P12 files at their places: the `fabric/` evidence files with their headings, the three SQL files, the dataflow and notebook stubs, and the Desktop-only route's `local-lake/build_layers.py`, each with a `TODO` line that names the task. It replaces none of your files.

It holds **no data, no Power BI project and no answers**. You still create every Fabric item, write every query, every line of M, SQL and Python, and every section.

## Copy it in (task 7)

First copy your own `profitview/` folder forward with the `tar` line in task 7. Then, in Git Bash, inside task 7's folder:

```bash
cp -rn ~/pbi-kit/starters/p12-profitview-fabric/. profitview/
```

`-n` never overwrites a file you have, and `/.` copies the starter's contents into your folder. This note arrives as `profitview/STARTER-p12.md`, beside P9's `STARTER.md` if you kept it; delete either when you no longer need it. From task 8 on, copy your own `profitview/` folder forward as each brief says. Never copy the starter again: it would bring back empty files.

## What is included

| Path | What it is |
|---|---|
| `fabric/bronze-silver-gold.md` | Tasks 7, 8, 9, 11: a Mermaid stub with the four boxes, one heading per layer and the pipeline |
| `fabric/sql/bronze_files.sql` | Task 7: DuckDB, control totals per monthly file |
| `fabric/dataflow.pq` | Task 8: one comment block per query with the columns and types it must end with, no M |
| `fabric/sql/checks.sql` | Tasks 8 and 9: T-SQL for the SQL analytics endpoint, parts 1 to 3 as headers |
| `fabric/notebooks/gold.py` | Task 9: the four `# %%` cells of `nb_gold` with their target columns, no SQL or pandas |
| `fabric/model-dl.md` | Task 10: six headings and two tables |
| `fabric/sql/next_month.sql` | Task 11: DuckDB, April 2026's lines and net profit |
| `fabric/cost.md` | Task 12: seven headings and the price table |
| `local-lake/build_layers.py` | Tasks 7 to 9, Desktop-only route: `land()`, `silver()`, `gold()` stubs and a `main()` that prints row counts |
| `local-lake/README.md` | What the Desktop-only route is, item by item |
| `dl/.gitkeep` | The empty folder for `ProfitViewDL.pbip` and `PnL.pbip` (task 10) |

Not in the starter: any Power BI project (you export `dl/ProfitViewDL.pbip` and save `dl/PnL.pbip` in task 10), any data, and the task-folder files `evidence.md`, `NOTES.md`, `AI_LOG.md` and `EXPLAIN.md`.

## Lines to add to your own files

**`README.md`** (task 13, the wrap-up). Add a section after part 1 with this heading; the brief says what goes in it:

```markdown
## ProfitView on Fabric
```

## Open and run it

- **DuckDB files** (`bronze_files.sql`, `next_month.sql`): they read `ledger/` and `next-month/` relative to `~/pbi-data/profitview`, so run them there. From your task folder in Git Bash:

  ```bash
  cd ~/pbi-data/profitview && duckdb -markdown < "$OLDPWD/profitview/fabric/sql/bronze_files.sql"; cd -
  ```

- **`checks.sql`**: paste one part at a time into the lakehouse's SQL analytics endpoint (New SQL query) and run it. On the Desktop-only route write the same parts in DuckDB over `lake/silver/` and `lake/gold/`.
- **`gold.py`**: text evidence of the notebook. Write the cells in Fabric, then export the notebook as Python (or copy each cell under its `# %%` line).
- **`build_layers.py`** (Desktop-only route): `uv run profitview/local-lake/build_layers.py` from your task folder. As shipped it stops at once with `NotImplementedError: TODO(task 7): …`: that is expected.

## Every TODO

| Task | Files |
|---|---|
| 7 | `fabric/sql/bronze_files.sql`, `fabric/bronze-silver-gold.md` `## Bronze`, `local-lake/build_layers.py` `land()` |
| 8 | `fabric/dataflow.pq`, `fabric/sql/checks.sql` part 1, `bronze-silver-gold.md` `## Silver`, `build_layers.py` `silver()` |
| 9 | `fabric/notebooks/gold.py`, `checks.sql` parts 2 and 3, `bronze-silver-gold.md` `## Gold`, `build_layers.py` `gold()` |
| 10 | `fabric/model-dl.md` (every section) |
| 11 | `fabric/sql/next_month.sql`, `bronze-silver-gold.md` `## Pipeline` and the Mermaid arrows |
| 12 | `fabric/cost.md` (every section) |
| 13 | none: `README.md` is yours (the heading above) |

Tasks 1 to 5 are learn cards and task 6 is the concept check: none has a file here. On the Fabric route you may leave `build_layers.py` as shipped; on the Desktop-only route you may leave `dataflow.pq` and `gold.py` as shipped and say so in `evidence.md`.

## What you still do yourself

Everything a task grades: the workspace, the lakehouse and every file you land; the dataflow, the notebook, the Direct Lake model and the pipeline (or `build_layers.py` on the Desktop-only route); every line of SQL, M, Python and DAX; the prices; the clean-up; and every number in `evidence.md`. Your counts and sums are your own: they must match your own `--monthly` files.
