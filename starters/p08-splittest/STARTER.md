# SplitTest Guided starter (P8)

A half-built `splittest/` folder for Guided students: the uv project (`pyproject.toml`, `uv.lock`, `.python-version`) with pandas, NumPy, SciPy, statsmodels, matplotlib and pytest at the kit's pins; one `# %%` file per analysis with its cells headed to match the briefs' cell numbers; the package `splittest/splittest/` with two stub functions; one skipped test file; and the headings of `MEMO.md` and `README.md`.
It holds **no data, no numbers and no answers**. Every cell after the setup lines holds a `TODO`, and every function raises `NotImplementedError` until you write it.

## Copy it in (task 7)

Make your data first (task 7, step 1). Then, in Git Bash, inside task 7's folder:

```bash
cp -r ~/pbi-kit/starters/p08-splittest splittest
cd splittest
uv sync
```

Then skip task 7's steps 2 and 3 (`uv init` and `uv add`): the project is set up with the versions from `~/pbi-kit/VERSIONS.md`. Start at step 4 in `describe.py`. This file comes with the folder as `splittest/STARTER.md`; delete it when you no longer need it. From task 8 on, copy your own `splittest/` folder forward with the `tar` line in each brief, which leaves out `.venv/`, then run `uv sync` again.

## What is included

| Path | What it is |
|---|---|
| `pyproject.toml`, `uv.lock`, `.python-version` | Python 3.12; pandas, NumPy, SciPy, statsmodels and matplotlib; dev tools `pytest` and `ruff`; `pythonpath = ["."]` under `[tool.pytest.ini_options]` |
| `describe.py`, `sampling.py`, `bootstrap.py`, `stores.py`, `confounder.py` | Week 1 (tasks 7 to 11): cell 1 sets `display.max_columns` and the data folder `DATA`; every other cell is a heading and a TODO |
| `design.py`, `fairness.py`, `result.py`, `guardrails.py`, `regression.py` | Week 2 (tasks 16 to 20), the same way. Cell 1 of the last four already calls `load_user_table(DATA)` |
| `splittest/__init__.py` | Empty: it makes `splittest/splittest/` a package you can import |
| `splittest/data.py` | `load_user_table(folder)`: the columns it must return, and `raise NotImplementedError` |
| `splittest/stats.py` | `compare_shares(hits_a, n_a, hits_b, n_b)`: the keys it must return, and `raise NotImplementedError` |
| `tests/test_stats.py` | Two skipped tests for `compare_shares`, with the case each one checks |
| `sql/store_by_channel.sql` | The `-- What:` and `-- Task:` header of task 11, no statement |
| `MEMO.md` | The six headings of task 21, in order |
| `README.md` | The headings of task 22 |
| `docs/` | Empty, for your figures |

## Run it

```bash
uv run python describe.py
uv run pytest
uv run ruff check
```

On the starter as shipped, `describe.py` and the other week-1 files run and print nothing; `uv run pytest` prints `2 skipped`; `ruff` prints `All checks passed!`. If Smart App Control blocks `pytest.exe`, run `uv run python -m pytest`.

`fairness.py`, `result.py`, `guardrails.py` and `regression.py` stop with `NotImplementedError: TODO(task 17)` until you write `load_user_table`. Run them from inside `splittest/`, so `from splittest.data import load_user_table` finds the package.

In VS Code, open a file and select **Run Cell** above each `# %%`. Choose the project's `.venv` as the kernel when VS Code asks.

## Every TODO

| Task | File | What you write |
|---|---|---|
| 7 | `describe.py` | The load, both summaries, the IQR line and count, the 20 largest orders, the histogram |
| 8 | `sampling.py` | The samples, the spread of means, the two histograms, both coverage tables |
| 9 | `bootstrap.py` | The resamples, the three intervals, the median, the interval without bulk orders, the histogram |
| 10 | `stores.py` | The store table, the shuffle test, both Welch tests |
| 11 | `confounder.py` | The channel mix, the pivot, the tests inside each channel, the same-mix comparison |
| 11 | `sql/store_by_channel.sql` | The one `SELECT` |
| 16 | `design.py` | The inputs, both sample sizes, your test's users, the other minimum effects |
| 17 | `splittest/data.py` | `load_user_table` |
| 17 | `fairness.py` | The row check, the split overall and per device, both balance tables, last month's spend |
| 18 | `splittest/stats.py` | `compare_shares` |
| 18 | `tests/test_stats.py` | Both tests: import, assert, delete the skip line |
| 18 | `result.py` | The headline both ways, the lift by day, early and late arrivals |
| 19 | `guardrails.py` | Orders with variant, refunds, support contacts, page load, the two segments, the weighted difference |
| 20 | `regression.py` | Orders with the user columns, the raw averages, the regression |
| 21 | `MEMO.md` | Every section |
| 22 | `README.md` | Every section |

Task 18 step 3 (`uv add --dev pytest` and `pythonpath`) is done: run `uv run pytest` and paste its last line. `evidence.md`, `NOTES.md`, `AI_LOG.md` and `EXPLAIN.md` sit in each task's folder, next to `splittest/`, as the briefs say: they are not in the starter.

## What you still do yourself

Every calculation, test, chart and SQL statement; both functions and both tests; every number in `evidence.md`; every sentence in `NOTES.md`, `MEMO.md`, `README.md` and `EXPLAIN.md`. Your data is yours alone (`--student <your-id>`), so your numbers are too.
