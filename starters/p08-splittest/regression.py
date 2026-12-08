# SplitTest week 2, task 20: explain order value with a regression.
# Run one cell at a time in VS Code, or the whole file with:  uv run python regression.py
# Run it from inside this folder (splittest/). Cell 1 needs load_user_table (task 17).

# %% Cell 1: one row per user
from pathlib import Path

import pandas as pd

from splittest.data import load_user_table

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "splittest"
table = load_user_table(DATA)

# %% Cell 2: one row per order
# TODO(task 20): read orders.csv and join `table` to it on user_id; call the result `orders`.

# %% Cell 3: raw averages
# TODO(task 20): mean order_value per variant and per device.

# %% Cell 4: the regression
# TODO(task 20): spend_k, then the OLS formula from the brief with statsmodels.formula.api;
# its params, conf_int() and rsquared.
