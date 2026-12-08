# MatchStats Guided starter (P7)

A half-built `matchstats/` folder for Guided students: the uv project (`pyproject.toml`, `uv.lock`, `.python-version`) with pandas, matplotlib, ipykernel and, for week 2, pytest; `analysis.py` with **both loads done**; and the week-2 package `matchstats/matchstats/` with every function as a stub, plus skipped tests.
It holds **no data and no answers**. Every analysis cell after the loads is an empty `# %%` cell with a `TODO`, and every function raises `NotImplementedError` until you write it.

## Copy it in (task 8)

In Git Bash, inside task 8's folder:

```bash
cp -r ~/pbi-kit/starters/p07-matchstats matchstats
cd matchstats
uv sync
```

Then skip task 8's step 1 (the project is set up) and steps 3 to 8 (the loads are done), but **read** every line of `match_row` until you can explain it: your mentor asks you to walk through it. Run step 2 if you have no match files yet. This file comes with the folder as `matchstats/STARTER.md`; delete it when you no longer need it. From task 9 on, copy your own `matchstats/` folder forward with the `tar` line in each brief, which leaves out `.venv/`.

## What is included

| Path | What it is |
|---|---|
| `pyproject.toml`, `uv.lock`, `.python-version` | Python 3.12 with `pandas`, `matplotlib` and `ipykernel`; dev tools `pytest` and `ruff`; `pythonpath = ["."]` for pytest. `uv sync` installs exactly the locked versions (the pins in `~/pbi-kit/VERSIONS.md`) |
| `analysis.py` | Cells `Setup`, `Balls` and `Matches` done; one empty cell with a TODO for each later task |
| `matchstats/__init__.py` | Empty: it makes `matchstats/` a package you can import |
| `matchstats/load.py`, `stats.py`, `reshape.py`, `form.py`, `report.py` | Week 2: each function's name, inputs and docstring, and `raise NotImplementedError` |
| `tests/test_load.py`, `test_stats.py`, `test_reshape.py`, `test_form.py` | Week 2: one skipped test for each case the briefs ask for, with a docstring; you write the asserts |
| `tests/fixtures/` | Empty. You copy `1527685.json` in task 19 and cut `1529281.json` in task 22 |
| `sql/check.sql` | The `-- What:` and `-- Task:` header of task 24, no statement |
| `charts/`, `docs/` | Empty folders for your charts and screenshots |

## Run it

```bash
uv run ~/pbi-kit/data/ipl/get_matches.py --out ~/pbi-data/matchstats/matches
uv run python analysis.py
uv run pytest
```

The first command prints `Saved 1243 match files to ...` (or more, once new matches are published). The second prints `balls`' shape `(17523, 16)`, its column types, and `matches`' shape `(1243, 11)`. The third prints `11 skipped`: every test waits for you. If Smart App Control blocks `pytest.exe`, run `uv run python -m pytest`.

In VS Code, open `analysis.py` and select **Run Cell** above each `# %%`. Choose the project's `.venv` as the kernel when VS Code asks.

## Week 2 with the starter

- **Task 19:** skip step 1 (pytest and `pythonpath` are set up) and fill the stubs in `load.py` and `stats.py` instead of making new files. For each test: import the function, write the asserts, delete the `@pytest.mark.skip` line.
- **Task 23:** run `uv add openpyxl` first, as step 1 says; `report.py` already ends with the `__main__` lines of step 9.
- **Task 24:** run `uv add duckdb` first, as step 1 says.

## Every TODO

| Task | File | What you write |
|---|---|---|
| 8 | `analysis.py`, cell `Checks` | Repeated keys, the runs check, totals, distinct counts, seasons, and the merge with `indicator=True` |
| 9 | `analysis.py`, cell `Batters` | Runs, balls faced, strike rate, the fair ranking, each team's top scorer |
| 10 | `analysis.py`, cell `Venues` | `batting_second`, the merge that proves it, the fair set, chase rates per ground |
| 11 | `analysis.py`, cell `Chart` | Runs per over for the top four teams, saved as `charts/runs_per_over.png` |
| 19 | `analysis.py`, cell `Matches` | Move the loader into the package and import it |
| 19 | `matchstats/load.py` | `match_row`, `load_matches` |
| 19 | `matchstats/stats.py` | `strike_rate`, `batting_second`, `chase_rates` |
| 19 | `tests/test_load.py`, `tests/test_stats.py` | The no-result fixture test and five tests of `stats.py` |
| 20 | `matchstats/reshape.py` | `batter_innings`, `scorecard`, `back_to_long` |
| 20 | `analysis.py`, cell `Reshape`; `tests/test_reshape.py` | The scorecard, the round trip, empty or zero, the `won` merge; the round-trip test |
| 21 | `matchstats/form.py` | `batter_form` with `runs_avg` and `sr_rolling` |
| 21 | `analysis.py`, cells `AI version` and `Form`; `tests/test_form.py` | The AI's code, your form table, the 21-day window, `charts/form.png`; three window tests |
| 22 | `matchstats/load.py` | `ball_rows`, `load_balls_json` |
| 22 | `analysis.py`, cells `Fixture` and `Five seasons`; `tests/test_load.py` | The cut fixture, the five-season CSV, the proof against `season.csv`, the season table; the fixture test |
| 23 | `matchstats/report.py` | `team_matches`, `summary`, `batters`, `write_report` |
| 23 | `analysis.py`, cell `Report check` | The Summary sheet read back and the second count |
| 24 | `sql/check.sql` | The one `SELECT` |
| 24 | `analysis.py`, cell `Same answer` | The pandas version, the SQL result and the outer merge |

No TODO for task 7 (the practice lives in the task folder's `practice/`, before this starter), task 12 (`FINDING.md` is your own writing from the first line, its title included) or task 25 (`README.md` and `EXPLAIN.md` are written in the wrap-up). `evidence.md` and `AI_LOG.md` sit in each task's folder, next to `matchstats/`, as the briefs say.

## What you still do yourself

Every check, groupby, merge and chart; every function body and every assert; the fixtures; the SQL; and every number in `evidence.md`, `FINDING.md` and `EXPLAIN.md`. The loads and the file layout are done; the analysis is yours.
