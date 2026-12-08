"""Load Cricsheet match files into Python and pandas.

Task 19 moves `match_row` and the loop from analysis.py into this file.
Task 22 adds `ball_rows` and `load_balls_json`, which flatten every delivery.
Read the files with encoding="utf-8": Windows does not read UTF-8 by default.
"""

from pathlib import Path

import pandas as pd


def match_row(path: Path) -> dict:
    """One match file -> a dictionary of 11 values from its "info" block.

    Keys: match_id (int, from the file name), season (always text), date (the first
    date), venue, team1, team2, toss_winner, toss_decision, winner, result, method.
    A tie or a no-result has no winner, and only a rain-shortened match has a method:
    winner, result and method are None when the file does not have them.
    """
    raise NotImplementedError("TODO(task 19): move match_row here from analysis.py")


def load_matches(folder: Path) -> pd.DataFrame:
    """Every <match_id>.json file in `folder` -> one row per match, 11 columns.

    Read the files in sorted order, so the table is the same on every laptop.
    """
    raise NotImplementedError("TODO(task 19): move your loop over the match files here")


def ball_rows(path: Path) -> list[dict]:
    """One match file -> one dictionary per delivery, super overs left out.

    Keys (14): match_id, season, match_date, innings (from 1), over_no (Cricsheet's
    over + 1), ball_no (from 1 in each over), batting_team, bowling_team, batter, bowler,
    runs_batter, runs_extras, runs_total, is_wide (True when the delivery's extras
    have the key "wides"; most deliveries have no "extras" at all).
    bowling_team is the team in info["teams"] that is not batting in that innings.
    """
    raise NotImplementedError("TODO(task 22): a loop over innings, overs and deliveries")


def load_balls_json(folder: Path, seasons: set[str]) -> pd.DataFrame:
    """Every delivery of the matches in `folder` whose season is in `seasons` (text,
    for example {"2025", "2026"}), as one DataFrame with the 14 columns of ball_rows."""
    raise NotImplementedError("TODO(task 22): keep the seasons given, then build the table")
