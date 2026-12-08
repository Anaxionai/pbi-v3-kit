# SplitTest week 1, task 9: a bootstrap interval for the average order value.
# Run one cell at a time in VS Code, or the whole file with:  uv run python bootstrap.py

# %% Cell 1: setup and load
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "splittest"
# TODO(task 9): load shop_orders.csv (all orders, bulk orders included) and `values`, a NumPy array.

# %% Cell 2: 2,000 resamples
# TODO(task 9): a seeded generator; 2,000 times draw len(values) orders with replacement, keep each mean.

# %% Cell 3: the bootstrap interval
# TODO(task 9): the 2.5th and 97.5th percentiles of the 2,000 means.

# %% Cell 4: the formula interval
# TODO(task 9): mean +/- 1.96 x standard error.

# %% Cell 5: SciPy
# TODO(task 9): scipy.stats.bootstrap with the percentile method and 2,000 resamples.

# %% Cell 6: the median
# TODO(task 9): bootstrap the median the same way.

# %% Cell 7: without bulk orders
# TODO(task 9): bootstrap the mean of orders below 30,000 rupees.

# %% Cell 8: a histogram
# TODO(task 9): the 2,000 bootstrap means with both interval ends as lines, saved as docs/bootstrap-means.png.
