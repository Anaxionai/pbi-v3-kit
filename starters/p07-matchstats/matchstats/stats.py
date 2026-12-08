"""The fair-comparison rules of MatchStats, tested in tests/test_stats.py (task 19)."""

import pandas as pd


def strike_rate(runs: int, balls: int) -> float | None:
    """Runs per 100 balls, rounded to 1 decimal. None when balls is 0.

    Example from the brief: 45 runs from 30 balls.
    """
    raise NotImplementedError("TODO(task 19): strike_rate with the 0-balls case")


def batting_second(row: pd.Series) -> str:
    """The team that batted second in one match row (columns team1, team2,
    toss_winner, toss_decision).

    If the toss winner chose to field, they batted second; if they chose to bat,
    the other team did.
    """
    raise NotImplementedError("TODO(task 19): move batting_second here from analysis.py")


def chase_rates(matches: pd.DataFrame, min_matches: int = 30) -> pd.DataFrame:
    """Chase win rate per ground, on the fair set of matches only.

    Leave out ties and no-results (no winner) and rain-shortened matches (a method).
    The ground is the venue text before the first comma. One row per ground with
    matches, chase_wins and chase_rate (in percent), keeping grounds with at least
    `min_matches` matches.
    """
    raise NotImplementedError("TODO(task 19): your fair filter and the groupby from task 10")
