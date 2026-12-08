"""Tests for splittest/stats.py (task 18). Run them with `uv run pytest` in splittest/.

Both tests are skipped until you write them. Write compare_shares first, then each test:
import what you test (from splittest.stats import compare_shares), assert the answer,
and delete the @pytest.mark.skip line.
"""

import pytest


@pytest.mark.skip(reason="TODO(task 18)")
def test_difference_on_a_hand_checked_case():
    """100 of 1,000 (A) against 120 of 1,000 (B): diff is B - A, which you can work out
    by hand. Compare floats with pytest.approx."""
    raise NotImplementedError("TODO(task 18)")


@pytest.mark.skip(reason="TODO(task 18)")
def test_p_value_matches_statsmodels():
    """The same case: your p equals the p-value of statsmodels' proportions_ztest
    (statsmodels.stats.proportion) on the same counts, B first."""
    raise NotImplementedError("TODO(task 18)")
