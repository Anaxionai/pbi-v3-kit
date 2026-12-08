"""Segment ChurnWatch customers and write segments.csv for Power BI (task 11).

Run it with `uv run python segments.py` from `churnwatch/python/`, then select Refresh in
Power BI: Python first, then Refresh.
"""

from pathlib import Path

import pandas as pd

DATA = Path.home() / "pbi-data" / "churnwatch"
OUT_FILE = DATA / "segments.csv"


def build_features(data_folder: Path) -> pd.DataFrame:
    """Return one row per customer, indexed by customer_id.

    Columns:
        avg_sessions  mean sessions a month, from usage_monthly.csv
        months        number of months with a usage row
        tickets       number of tickets, 0 when none
        churned       1 if the customer has a cancelled or expired subscription, else 0

    Every customer in customers.csv must get a row, and no personal column may be read.
    """
    raise NotImplementedError("TODO(task 11): build the features, one row per customer")


def assign_segment(features: pd.DataFrame) -> pd.Series:
    """Return a segment name for every row of features, with the same index.

    features has at least avg_sessions, months and tickets. Use rules with thresholds,
    or k-means on scaled features with random_state=0. Give 3 to 5 segments plain names
    a manager can use. Edge cases the tests check: one name per customer, no missing names,
    and each hand-made edge customer lands in the segment you meant.
    """
    raise NotImplementedError("TODO(task 11): assign 3 to 5 named segments")


if __name__ == "__main__":
    pd.set_option("display.max_columns", None)
    # TODO(task 11): build the features, assign the segments, and write OUT_FILE with two
    #   columns only, customer_id and segment (index=False, lineterminator="\n").
    #   Then print each segment's size, median features and churn rate.
    raise NotImplementedError("TODO(task 11): write segments.csv and print the segment table")
