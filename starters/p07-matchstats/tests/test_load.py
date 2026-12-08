"""Tests for matchstats/load.py (tasks 19 and 22). Run them with `uv run pytest` in matchstats/.

The fixtures are real Cricsheet files you copy or cut into tests/fixtures/ yourself:
1527685.json in task 19 and the cut-down 1529281.json in task 22. Each test is skipped
until you write it: import what you test, assert the known answer, delete the skip line.
"""

from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.mark.skip(reason="TODO(task 19)")
def test_match_row_on_the_no_result_match():
    """match_row on FIXTURES / "1527685.json", the 2026 no-result match:
    winner, result and season as task 19 step 8 says."""
    raise NotImplementedError("TODO(task 19)")


@pytest.mark.skip(reason="TODO(task 22)")
def test_ball_rows_on_the_cut_tie():
    """ball_rows on FIXTURES / "1529281.json", cut to one over per innings:
    your hand count of balls outside the super over, their runs, and only
    innings 1 and 2."""
    raise NotImplementedError("TODO(task 22)")
