# SplitTest week 1, task 7: describe a year of shop orders per segment.
# Run one cell at a time in VS Code (Run Cell above each "# %%"), or the whole file with:
#     uv run python describe.py
# Data: make it first with  uv run ~/pbi-kit/data/splittest/make_experiment.py --student <your-id>
# The data stays in ~/pbi-data/splittest/, outside the repository.

# %% Cell 1: setup and load
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)  # print every column, never "..." in place of some
DATA = Path.home() / "pbi-data" / "splittest"
# TODO(task 7): read DATA / "shop_orders.csv" into `shop`.
# Add the other imports you need here as you go (cell 6 draws with matplotlib.pyplot).

# %% Cell 2: the overall summary
# TODO(task 7): describe order_value.

# %% Cell 3: per segment
# TODO(task 7): describe order_value per segment, with the 25th, 50th, 75th and 90th percentiles.

# %% Cell 4: the IQR rule
# TODO(task 7): Q1, Q3, the line Q3 + 1.5 x (Q3 - Q1), and how many orders lie above it.

# %% Cell 5: the largest orders
# TODO(task 7): the 20 largest orders. Look at segment, store, channel and date.

# %% Cell 6: a histogram
# TODO(task 7): orders below 5,000 rupees, 50 bins, saved as docs/order-values.png.
