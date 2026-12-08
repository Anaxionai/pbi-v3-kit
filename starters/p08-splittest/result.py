# SplitTest week 2, task 18: the result, with a confidence interval and a test.
# Run one cell at a time in VS Code, or the whole file with:  uv run python result.py
# Run it from inside this folder (splittest/). Cell 1 needs load_user_table (task 17).

# %% Cell 1: one row per user
from pathlib import Path

import pandas as pd

from splittest.data import load_user_table

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "splittest"
table = load_user_table(DATA)

# %% Cell 2: the headline with your function
# TODO(task 18): users, buyers and conversion per variant, then compare_shares from splittest.stats.

# %% Cell 3: the headline with statsmodels
# TODO(task 18): proportions_ztest and confint_proportions_2indep (both in
# statsmodels.stats.proportion), B first, next to your numbers.

# %% Cell 4: the lift by day
# TODO(task 18): B - A for each day, as a line chart saved as docs/lift-by-day.png.

# %% Cell 5: early and late arrivals
# TODO(task 18): compare_shares for days 1 to 3 and for days 4 to 21, and the z for the change.
