"""Comparing two shares (task 18), tested in tests/test_stats.py."""


def compare_shares(hits_a: int, n_a: int, hits_b: int, n_b: int) -> dict:
    """Compare the share hits_b / n_b with hits_a / n_a.

    Returns a dictionary with the keys:
      rate_a, rate_b  the two shares,
      diff            rate_b - rate_a (B - A),
      se              the standard error of diff,
      low, high       the 95% interval for diff (Wald),
      p               the two-sided p-value of the pooled z-test.
    The formulas are in the Stuck lines of task 18. Task 19 reuses this function for
    refunds per order and for support contacts per user.
    """
    raise NotImplementedError("TODO(task 18): compare_shares")
