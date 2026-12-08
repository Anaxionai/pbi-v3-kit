# SplitTest week 1, task 10: do the two stores really differ?
# Run one cell at a time in VS Code, or the whole file with:  uv run python stores.py

# %% Cell 1: setup and load
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "splittest"
# TODO(task 10): load shop_orders.csv into `shop`.

# %% Cell 2: per store
# TODO(task 10): count, mean and median of order_value per store.

# %% Cell 3: the shuffle test
# TODO(task 10): 2,000 shuffles of the store labels, Lakeside minus City Centre each time, the
# p-value, and the histogram with the observed line saved as docs/store-shuffle.png.

# %% Cell 4: Welch's t-test
# TODO(task 10): scipy.stats.ttest_ind with equal_var=False: the p-value and the 95% interval.

# %% Cell 5: without bulk orders
# TODO(task 10): the Welch test again on orders below 30,000 rupees.
