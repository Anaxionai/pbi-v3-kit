"""Tests for make_ledger.py, on a small run (--scale 0.05) so they take seconds.

Run them from the kit folder:

    uv run --no-project --with pytest python -m pytest data/profitview
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import pytest

HERE = Path(__file__).parent
SCRIPT = HERE / "make_ledger.py"
SCALE = "0.05"

HEADERS = {
    "chart_of_accounts.csv": "account_id,account_name,parent_id,account_type,sign,level,sort_order",
    "cost_centres.csv": "cost_centre_id,cost_centre_name,cost_centre_group",
    "gl_lines.csv": "line_id,journal_id,posting_date,entered_date,account_id,cost_centre_id,amount,description",
    "budget.csv": "month,account_group_id,cost_centre_id,amount",
}


def run(*args: str) -> subprocess.CompletedProcess:
    """Run the script the way a student does."""
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, check=False)


def make(folder: Path, student: str) -> Path:
    """Make a small monthly data set for one student and return its folder."""
    result = run("--student", student, "--out", str(folder), "--scale", SCALE, "--monthly")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Check: OK" in result.stdout
    return folder


def hashes(folder: Path) -> dict[str, str]:
    """SHA-256 of every file under a folder."""
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(folder.rglob("*.csv"))}


def rows(path: Path) -> list[list[str]]:
    """The rows of a kit CSV file without its header."""
    return [line.split(",") for line in path.read_text(encoding="utf-8").splitlines()[1:]]


@pytest.fixture(scope="module")
def asha(tmp_path_factory) -> Path:
    return make(tmp_path_factory.mktemp("asha"), "asha01")


def test_same_student_gives_identical_files(asha, tmp_path):
    again = make(tmp_path / "again", "Asha01 ")  # case and spaces do not matter
    assert hashes(asha) == hashes(again)
    assert len(hashes(asha)) == 4 + 24 + 2


def test_next_month_budget_has_budget_columns(asha):
    """next-month/budget-2026-04.csv: budget.csv's columns, April 2026 only, known groups and centres."""
    path = asha / "next-month" / "budget-2026-04.csv"
    assert path.read_text(encoding="utf-8").splitlines()[0] == HEADERS["budget.csv"]
    april = rows(path)
    assert april and {r[0] for r in april} == {"2026-04"}
    budget = rows(asha / "budget.csv")
    assert {(r[1], r[2]) for r in april} <= {(r[1], r[2]) for r in budget}
    assert all(r[3].endswith(".00") for r in april)


def test_different_students_get_different_numbers(asha, tmp_path):
    ravi = make(tmp_path / "ravi", "ravi02")
    assert (ravi / "gl_lines.csv").read_bytes() != (asha / "gl_lines.csv").read_bytes()
    assert (ravi / "budget.csv").read_bytes() != (asha / "budget.csv").read_bytes()


def test_column_contract_and_line_endings(asha):
    for name, header in HEADERS.items():
        data = (asha / name).read_bytes()
        assert b"\r" not in data, f"{name} has CRLF line endings"
        assert data.decode("utf-8").split("\n", 1)[0] == header
    assert (asha / "ledger" / "2024-04.csv").read_text(encoding="utf-8").split("\n", 1)[0] == HEADERS["gl_lines.csv"]
    assert (asha / "next-month" / "2026-04.csv").exists()


def test_hierarchy_has_four_levels_and_the_facts_use_the_right_grain(asha):
    chart = rows(asha / "chart_of_accounts.csv")
    level = {r[0]: int(r[5]) for r in chart}
    parent = {r[0]: r[2] for r in chart}
    assert [r[0] for r in chart if r[2] == ""] == ["PL"]
    assert set(level.values()) == {1, 2, 3, 4}
    for account, lvl in level.items():
        if lvl > 1:
            assert level[parent[account]] == lvl - 1
    assert 60 <= sum(1 for v in level.values() if v == 4) <= 90
    assert {r[4] for r in rows(asha / "gl_lines.csv")} <= {a for a, v in level.items() if v == 4}
    assert {r[1] for r in rows(asha / "budget.csv")} <= {a for a, v in level.items() if v == 3}
    months = {r[0] for r in rows(asha / "budget.csv")}
    assert len(months) == 24 and min(months) == "2024-04" and max(months) == "2026-03"


def test_one_late_posting_sits_in_a_later_months_file(asha):
    lines = rows(asha / "gl_lines.csv")
    late = [r for r in lines if r[3][:7] != r[2][:7]]
    assert len(late) == 1
    line = late[0]
    posted_month, entered_month = line[2][:7], line[3][:7]
    assert entered_month > posted_month
    assert line in rows(asha / "ledger" / f"{entered_month}.csv")
    assert line not in rows(asha / "ledger" / f"{posted_month}.csv")


def test_every_reversal_undoes_its_journal_exactly(asha):
    journals = defaultdict(list)
    for r in rows(asha / "gl_lines.csv"):
        journals[r[1]].append(r)
    reversals = {j: ls for j, ls in journals.items() if ls[0][7].startswith("Reversal of ")}
    assert len(reversals) >= 5
    for lines in reversals.values():
        copy = journals[lines[0][7].removeprefix("Reversal of ")]
        assert sorted((r[4], r[5], r[6]) for r in copy) == sorted(
            (r[4], r[5], r[6].removeprefix("-") if r[6].startswith("-") else "-" + r[6]) for r in lines)


def test_monthly_files_hold_exactly_the_ledger(asha):
    ledger = rows(asha / "gl_lines.csv")
    monthly = [r for p in sorted((asha / "ledger").glob("*.csv")) for r in rows(p)]
    assert monthly == ledger
    following = rows(asha / "next-month" / "2026-04.csv")
    assert int(following[0][0]) == int(ledger[-1][0]) + 1
    assert {r[2][:7] for r in following} == {"2026-04"}


def test_check_says_ok_and_spots_wrong_files(asha, tmp_path):
    result = run("--student", "asha01", "--out", str(asha), "--scale", SCALE, "--check")
    assert result.stdout.strip() == "OK"
    wrong = run("--student", "ravi02", "--out", str(asha), "--scale", SCALE, "--check")
    assert wrong.returncode == 1 and "ravi02" in wrong.stdout
    edited = make(tmp_path / "edited", "asha01")
    budget = edited / "budget.csv"
    budget.write_bytes(budget.read_bytes().replace(b"00000.00\n", b"00001.00\n", 1))
    changed = run("--student", "asha01", "--out", str(edited), "--scale", SCALE, "--check")
    assert changed.returncode == 1 and "budget.csv" in changed.stdout
