# SplitTest week 1, task 11: a third column that changes the store comparison.
# Run one cell at a time in VS Code, or the whole file with:  uv run python confounder.py

# %% Cell 1: setup and load
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "splittest"
# TODO(task 11): load shop_orders.csv into `shop`.

# %% Cell 2: channel mix
# TODO(task 11): each store's share of online and in-store orders.

# %% Cell 3: value by channel
# TODO(task 11): mean order_value per channel.

# %% Cell 4: store by channel
# TODO(task 11): mean order_value by channel and store, with an All row and column.

# %% Cell 5: tests inside each channel
# TODO(task 11): Welch tests of Lakeside against City Centre inside each channel, with and
# without orders of 30,000 rupees or more.

# %% Cell 6: a same-mix comparison
# TODO(task 11): both stores weighted by the shop's overall online share.
