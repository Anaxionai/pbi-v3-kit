# MatchStats: Python and pandas on IPL ball-by-ball data.
# Run one cell at a time in VS Code (Run Cell above each "# %%"), or the whole file with:
#     uv run python analysis.py
# Data stays out of Git: season.csv is read from the course kit (~/pbi-kit), and the match
# files from ~/pbi-data/matchstats/matches (get_matches.py downloads them; see STARTER.md).
# Match data from Cricsheet (https://cricsheet.org/), licensed under the Open Data Commons
# Attribution License 1.0 (https://opendatacommons.org/licenses/by/1-0/).

# %% Setup (done for you)
import json
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)  # print every column, never "..." in place of some
DATA = Path.home() / "pbi-data/matchstats"

# %% Balls: every ball of the 2026 season (done for you)
balls = pd.read_csv(Path.home() / "pbi-kit/data/ipl/season.csv")
print(balls.shape)
print(balls.dtypes)


# %% Matches: one row per match file (done for you)
# TODO(task 19): move match_row and the loop into matchstats/load.py (match_row and
# load_matches), delete them here, and import what you need from the package instead.
def match_row(path):
    """One match file -> a dictionary of 11 values from its "info" block.

    A tie or a no-result has no winner, and only a rain-shortened match has a method,
    so those three come from outcome.get(...), which gives None when a key is missing.
    """
    info = json.loads(path.read_text(encoding="utf-8"))["info"]
    outcome = info["outcome"]
    return {
        "match_id": int(path.stem),
        "season": str(info["season"]),  # Cricsheet writes 2009 as a number and "2007/08" as text
        "date": info["dates"][0],
        "venue": info["venue"],
        "team1": info["teams"][0],
        "team2": info["teams"][1],
        "toss_winner": info["toss"]["winner"],
        "toss_decision": info["toss"]["decision"],
        "winner": outcome.get("winner"),
        "result": outcome.get("result"),
        "method": outcome.get("method"),
    }


rows = []
for path in sorted((DATA / "matches").glob("*.json")):
    rows.append(match_row(path))
matches = pd.DataFrame(rows)
print(matches.shape)

# %% Checks
# TODO(task 8): repeated keys (match_id, innings, over_no, ball_no); rows where runs_total is
# not runs_batter + runs_extras; total runs; distinct matches, teams and venues;
# matches["season"].value_counts().sort_index(); and how many balls find their match in
# `matches` (merge with indicator=True).

# %% Batters
# TODO(task 9): runs, balls faced, innings, fours, sixes and strike rate per batter;
# a fair ranking with a minimum number of balls; each team's top scorer.

# %% Venues
# TODO(task 10): batting_second(row) and matches["chasing_team"]; the merge that proves it;
# the fair set of matches; chase rates per ground with one_match_moves and a minimum.

# %% Chart
# TODO(task 11): runs per over for the four teams with most 2026 wins, as a rate per innings;
# save the chart as charts/runs_per_over.png.

# ---- Week 2 (week 15): the cells below stay empty until their task ----

# %% Reshape
# TODO(task 20): one team's scorecard from matchstats.reshape: its shape, first five rows,
# empty cells and zeros; the round trip with back_to_long; empty or zero for one batter;
# the `won` merge with validate="many_to_one"; the top scorer in matches won and lost.

# %% AI version
# TODO(task 21): run chat AI's 5-match rolling average here, unchanged, to compare with yours.

# %% Form
# TODO(task 21): batter_form from matchstats.form for your batter; the 21-day window and its
# counts; the chart saved as charts/form.png.

# %% Fixture
# TODO(task 22): cut ~/pbi-data/matchstats/matches/1529281.json to the first over of each
# innings and write it to tests/fixtures/1529281.json.

# %% Five seasons
# TODO(task 22): load_balls_json for 2022 to 2026, saved as ~/pbi-data/matchstats/balls-2022-2026.csv;
# 2026 proved equal to `balls` key by key; the per-season table with rates.

# %% Report check
# TODO(task 23): call write_report for both dates (so this file reruns on an empty ~/pbi-data),
# read each Summary sheet back with pd.read_excel, and count the same matches and wins from `matches`.

# %% Same answer
# TODO(task 24): the pandas version of sql/check.sql, the SQL result read with duckdb.sql(...),
# and the outer merge of the two on batter.
