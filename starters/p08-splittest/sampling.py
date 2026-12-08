# SplitTest week 1, task 8: simulate sampling and count how often intervals cover the truth.
# Run one cell at a time in VS Code, or the whole file with:  uv run python sampling.py

# %% Cell 1: setup and load
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "splittest"
# TODO(task 8): load shop_orders.csv as in describe.py, then `ordinary`: the order values
# below 30,000 rupees as a NumPy array. Its mean is the truth.

# %% Cell 2: 1,000 samples of 20
# TODO(task 8): a seeded generator, 1,000 samples of 20 orders without replacement, each sample's mean.

# %% Cell 3: the spread of sample means
# TODO(task 8): the standard deviation of the means against s / sqrt(n), for 20, 100 and 400 orders.

# %% Cell 4: two histograms
# TODO(task 8): the means of samples of 20 and of 400 on one figure, saved as docs/sample-means.png.

# %% Cell 5: coverage, ordinary orders
# TODO(task 8): for n = 20, 100 and 400, how many of 1,000 intervals mean +/- 1.96 x standard error
# contain the truth.

# %% Cell 6: coverage, all orders
# TODO(task 8): cell 5 again on all orders, with the mean of all orders as the truth.
