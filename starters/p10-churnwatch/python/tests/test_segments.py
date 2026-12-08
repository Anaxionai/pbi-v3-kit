"""Tests for assign_segment (task 11). Remove each skip mark when you write the test."""

import pandas as pd
import pytest

from segments import assign_segment

# Four hand-made customers, one per edge of your segments.
# TODO(task 11): change the values and the index names so each row sits at one edge of your rules.
EDGES = pd.DataFrame(
    {
        "avg_sessions": [0.0, 0.0, 0.0, 0.0],
        "months": [0, 0, 0, 0],
        "tickets": [0, 0, 0, 0],
    },
    index=["edge_1", "edge_2", "edge_3", "edge_4"],
)


@pytest.mark.skip(reason="TODO(task 11)")
def test_one_segment_per_customer():
    result = assign_segment(EDGES)
    assert list(result.index) == list(EDGES.index)
    assert result.notna().all()


@pytest.mark.skip(reason="TODO(task 11)")
def test_edges():
    result = assign_segment(EDGES)
    # TODO(task 11): one assert per edge customer, with the segment name you expect.
    assert result is not None
