"""The weekly team report, written to Excel with one command (task 23).

Run it from matchstats/ (after `uv add openpyxl`):
    uv run python -m matchstats.report "Gujarat Titans" 2026-05-03

It reads the 2026 rows of ~/pbi-data/matchstats/balls-2022-2026.csv (task 22) and the
matches table from load_matches, and writes
~/pbi-data/matchstats/reports/<team-in-lower-case-with-hyphens>-<YYYY-Www>.xlsx,
outside the repository.
"""

from pathlib import Path

import pandas as pd


def team_matches(balls: pd.DataFrame, matches: pd.DataFrame, team: str, until: str) -> pd.DataFrame:
    """One row per match of `team` up to and including the date `until`.

    Columns: date, opponent, venue, result (won, lost, tie or no result),
    runs scored and runs conceded. A tie is a tie, even when a super over
    decided the winner.
    """
    raise NotImplementedError("TODO(task 23): one row per team match")


def summary(games: pd.DataFrame) -> pd.DataFrame:
    """A two-column table: Matches, Won, Lost, Tied or no result, Win rate %,
    Runs scored per match and Runs conceded per match."""
    raise NotImplementedError("TODO(task 23): the Summary sheet")


def batters(balls: pd.DataFrame, team: str, until: str) -> pd.DataFrame:
    """Runs, balls faced without wides and strike rate per batter of `team` up to
    `until`, for batters with at least 30 balls, sorted by runs."""
    raise NotImplementedError("TODO(task 23): the Batters sheet")


def write_report(team: str, until: str) -> Path:
    """Write sheets Summary, Matches and Batters, add a bar chart of runs scored per
    match to Matches, widen column A, and return the path of the file.

    Name: the team in lower case with hyphens, a hyphen, the ISO week of `until`
    (pd.Timestamp(until).strftime("%G-W%V")) and .xlsx, in
    ~/pbi-data/matchstats/reports/ (make the folder if it is missing).
    """
    raise NotImplementedError("TODO(task 23): ExcelWriter, then load_workbook for the chart")


if __name__ == "__main__":
    import sys

    print(write_report(sys.argv[1], sys.argv[2]))
