# %% Settings and the data folder
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)
DATA = Path.home() / "pbi-data" / "churnwatch"
print(DATA)

# %% Load the data: one row per customer
# TODO(task 9): build df, one row per customer (customer_id), with these columns:
#   churned  1 if the customer has a cancelled or expired subscription, else 0
#   plan_id  the customer's plan (every customer has one plan)
#   tickets  the customer's number of tickets, 0 when they have none
#   and age_band, acquisition_channel and region from customers.csv, for the factor cell below
# Read only the columns you need: never full_name, email or phone.

# %% Churn rate by plan, by tickets, and mean tickets of churned and staying customers
# TODO(task 9): churn rate by plan_id; churn rate by ticket count in groups 0, 1, 2 and 3+;
#   df.groupby("churned")["tickets"].mean(). Paste each result into evidence.md.

# %% Mean tickets per group of each other factor, then hold one fixed
# TODO(task 9): mean tickets per group of each factor (plan, age band, channel, region).
#   Hold fixed the factor where they differ most: groupby([<factor>, "churned"])["tickets"].mean().

# %% AI move: test two reasons for the plan with the highest churn
# TODO(task 9): two tests of reasons your data can check, for example from cancel_reason or the
#   ticket categories of that plan against the others.

# %% Churn by age band, overall and within each group of your task 9 factor
# TODO(task 12): churn rate by age_band for all customers, then within each group of the factor
#   you held fixed in task 9. Paste both into evidence.md.
