"""Tests for matchstats/form.py (task 21). Run them with `uv run pytest` in matchstats/.

Type six innings of one batter (match_date, runs, balls) and check one window by hand.
"""

import pytest


@pytest.mark.skip(reason="TODO(task 21)")
def test_first_four_averages_are_empty():
    """With window=5, runs_avg is empty for the first four innings."""
    raise NotImplementedError("TODO(task 21)")


@pytest.mark.skip(reason="TODO(task 21)")
def test_fifth_average_is_the_mean_of_the_first_five():
    """runs_avg on the fifth innings equals the mean you work out by hand."""
    raise NotImplementedError("TODO(task 21)")


@pytest.mark.skip(reason="TODO(task 21)")
def test_sixth_strike_rate_comes_from_sums():
    """sr_rolling on the sixth innings is 100 x the sum of runs / the sum of balls
    of innings 2 to 6, not the mean of five strike rates."""
    raise NotImplementedError("TODO(task 21)")
