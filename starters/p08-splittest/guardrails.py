# SplitTest week 2, task 19: the guardrail metrics and the two segments agreed before the test.
# Run one cell at a time in VS Code, or the whole file with:  uv run python guardrails.py
# Run it from inside this folder (splittest/). Cell 1 needs load_user_table (task 17).

# %% Cell 1: one row per user
from pathlib import Path

import pandas as pd

from splittest.data import load_user_table

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "splittest"
table = load_user_table(DATA)

# %% Cell 2: orders with their variant
# TODO(task 19): orders.csv joined to `table` for variant.

# %% Cell 3: refunds
# TODO(task 19): refunded orders per order by variant, with compare_shares.

# %% Cell 4: support contacts
# TODO(task 19): the share of users with a support contact by variant, with compare_shares.

# %% Cell 5: page load
# TODO(task 19): checkout_view rows of events.csv with variant and device; mean page_load_ms per
# variant with a Welch test, overall and inside each device.

# %% Cell 6: the two agreed segments
# TODO(task 19): for device and for is_returning only: users, conversion in A and B, B - A, the
# 95% interval and the p-value per segment.

# %% Cell 7: a weighted difference
# TODO(task 19): only if every segment of one dimension goes against the headline: the weighted
# average of their B - A (weights: each segment's share of users).
