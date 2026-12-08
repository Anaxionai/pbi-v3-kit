# SplitTest week 2, task 17: did the test split users as planned, and fairly?
# Run one cell at a time in VS Code, or the whole file with:  uv run python fairness.py
# Run it from inside this folder (splittest/), so `from splittest.data import ...` finds the package.
# Until you write load_user_table (task 17), cell 1 stops with "NotImplementedError: TODO(task 17)".

# %% Cell 1: one row per user
from pathlib import Path

import pandas as pd

from splittest.data import load_user_table

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "splittest"
table = load_user_table(DATA)
# TODO(task 17): check that `table` has one row per user, as many as users.csv.

# %% Cell 2: the sample-ratio check
# TODO(task 17): users per variant, the B share, and scipy.stats.chisquare against an equal split.

# %% Cell 3: the same check inside each device
# TODO(task 17): users in A and B, the B share and the p-value per device.

# %% Cell 4: balance
# TODO(task 17): device by variant and is_returning by variant, each with a B share column and
# scipy.stats.chi2_contingency on the A and B counts.

# %% Cell 5: last month's spend
# TODO(task 17): mean last_month_spend per variant, with a Welch test.
