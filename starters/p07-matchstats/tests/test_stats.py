"""Tests for matchstats/stats.py (task 19). Run them with `uv run pytest` in matchstats/.

Each test is skipped until you write it. Write the function first, then the test:
import what you test (for example `from matchstats.stats import strike_rate`),
assert an answer you worked out by hand, and delete the @pytest.mark.skip line.
"""

import pytest


@pytest.mark.skip(reason="TODO(task 19)")
def test_strike_rate_45_runs_from_30_balls():
    """45 runs from 30 balls gives the strike rate you work out by hand."""
    raise NotImplementedError("TODO(task 19)")


@pytest.mark.skip(reason="TODO(task 19)")
def test_strike_rate_is_none_for_0_balls():
    """A batter who faced no balls has no strike rate: None, not an error."""
    raise NotImplementedError("TODO(task 19)")


@pytest.mark.skip(reason="TODO(task 19)")
def test_batting_second_after_field():
    """A match row where the toss winner chose to field."""
    raise NotImplementedError("TODO(task 19)")


@pytest.mark.skip(reason="TODO(task 19)")
def test_batting_second_after_bat():
    """A match row where the toss winner chose to bat."""
    raise NotImplementedError("TODO(task 19)")


@pytest.mark.skip(reason="TODO(task 19)")
def test_chase_rates_on_four_typed_matches():
    """Four matches you type: give one no winner and one a method of "D/L",
    so the test proves both are left out."""
    raise NotImplementedError("TODO(task 19)")
