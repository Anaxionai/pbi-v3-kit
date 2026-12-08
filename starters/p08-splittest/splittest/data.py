"""One row per user in the checkout test (task 17). fairness.py, result.py, guardrails.py
and regression.py all start from this table, so check it before you use it."""

from pathlib import Path

import pandas as pd


def load_user_table(folder: Path) -> pd.DataFrame:
    """Read the experiment files in `folder` (~/pbi-data/splittest) -> one row per user.

    Start from assignments.csv and join users.csv on user_id (a left join that must be
    one to one). Columns it must return:
      user_id, variant, assigned_at (a timestamp),
      signup_date, device, country_region, is_returning, last_month_spend (from users.csv),
      orders             orders per user from orders.csv, 0 for a user with none,
      converted          True when orders > 0,
      contacted_support  True when the user has a support_contact row in events.csv,
      day                1 to 21: the test day of assigned_at (the test starts on 2026-10-05).
    The row count must equal the number of rows in users.csv.
    """
    raise NotImplementedError("TODO(task 17): build one row per user from the four files")
