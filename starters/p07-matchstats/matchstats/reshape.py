"""Tidy and wide tables of the season (task 20), tested in tests/test_reshape.py."""

import pandas as pd


def batter_innings(balls: pd.DataFrame) -> pd.DataFrame:
    """One row per match_id, match_date, batting_team and batter, with
    runs (sum of runs_batter) and balls (count of balls)."""
    raise NotImplementedError("TODO(task 20): the tidy innings table")


def scorecard(innings: pd.DataFrame, team: str) -> pd.DataFrame:
    """One team's batters as rows and match dates as columns, runs in the cells.

    Do not fill the empty cells: an empty cell means the batter did not bat,
    which is not the same as a score of 0.
    """
    raise NotImplementedError("TODO(task 20): pivot_table, without filling empty cells")


def back_to_long(wide: pd.DataFrame) -> pd.DataFrame:
    """A scorecard back to tidy rows: batter, match_date, runs, with the empty cells
    dropped, so it has as many rows as the team's innings."""
    raise NotImplementedError("TODO(task 20): reset_index, melt, then drop the empty runs")
