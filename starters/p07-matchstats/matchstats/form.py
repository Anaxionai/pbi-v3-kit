"""A batter's form over the season (task 21), tested in tests/test_form.py."""

import pandas as pd


def batter_form(innings: pd.DataFrame, batter: str, window: int = 5) -> pd.DataFrame:
    """The batter's rows of batter_innings, sorted by match_date, with two new columns.

    runs_avg: the mean runs of the last `window` innings, rounded to 1 decimal.
        The first window - 1 rows stay empty on purpose.
    sr_rolling: 100 x the runs of the last `window` innings divided by their balls:
        a rate from totals, not an average of strike rates.
    """
    raise NotImplementedError("TODO(task 21): rolling windows over the batter's innings")
