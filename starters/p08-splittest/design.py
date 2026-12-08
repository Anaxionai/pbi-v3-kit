# SplitTest week 2, task 16: the sample size the checkout test needed.
# Run one cell at a time in VS Code, or the whole file with:  uv run python design.py
# The inputs are the facts the team agreed before the test: ~/pbi-kit/data/splittest/README.md, section Week 2.

# %% Cell 1: setup and the agreed inputs
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "splittest"
# TODO(task 16): baseline, minimum_effect, alpha and power, copied from the README's Week 2 section.

# %% Cell 2: statsmodels
# TODO(task 16): proportion_effectsize and NormalIndPower().solve_power; round up.
# (proportion_effectsize is in statsmodels.stats.proportion, NormalIndPower in statsmodels.stats.power.)

# %% Cell 3: the two-shares formula
# TODO(task 16): the formula in the brief's Stuck line, with scipy.stats.norm.ppf.

# %% Cell 4: the users your test got
# TODO(task 16): users per variant in assignments.csv, users per variant per day, and the day
# the test reached the size it needed.

# %% Cell 5: other minimum effects
# TODO(task 16): cell 2 again for 0.5 point and 2 points.
