"""Tests for make_subscribers.py.

Run them from the kit folder (or from anywhere, with the path to this folder):

    uv run --no-project --with pytest python -m pytest data/churnwatch -q

They use small runs (a few thousand customers), so they take about 20 seconds.
"""

import csv
import io
import itertools
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import make_subscribers as gen
import pytest

HERE = Path(__file__).parent
SCRIPT = HERE / "make_subscribers.py"
SMALL = 6000  # customers in the small test runs

# The column contract that README.md promises.
CONTRACT = {
    "customers.csv": "customer_id,signup_date,region,age_band,acquisition_channel,full_name,email,phone",
    "plans.csv": "plan_id,plan_name,monthly_price",
    "subscriptions.csv": "subscription_id,customer_id,plan_id,start_date,end_date,status,cancel_reason",
    "usage_monthly.csv": "customer_id,month,sessions,minutes",
    "tickets.csv": "ticket_id,customer_id,opened_at,category,resolved_hours",
    "payments.csv": "payment_id,customer_id,month,amount,status",
}


@pytest.fixture(scope="module")
def tables():
    """One small run for student test01, kept for every test that only reads it."""
    return gen.generate("test01", SMALL)


def rows(tables, name):
    """The rows of one file as dicts, read back through the csv module."""
    return list(csv.DictReader(io.StringIO(gen.to_csv_text(tables[name]))))


def test_same_student_gives_identical_files(tmp_path):
    first, second = tmp_path / "first", tmp_path / "second"
    for folder in (first, second):
        subprocess.run([sys.executable, str(SCRIPT), "--student", "test01", "--customers", "1500",
                        "--out", str(folder)], check=True, capture_output=True, text=True)
    for name in CONTRACT:
        assert (first / name).read_bytes() == (second / name).read_bytes(), name


def test_student_id_ignores_case_and_spaces():
    assert gen.generate(" Test01 ", 1000) == gen.generate("test01", 1000)


def test_two_students_get_different_data():
    a, b = gen.settings_for("test01"), gen.settings_for("test02")
    assert a != b
    assert gen.generate("test01", 1000)["payments.csv"] != gen.generate("test02", 1000)["payments.csv"]


def test_column_contract_and_file_format(tmp_path, tables):
    gen.write_files(tables, tmp_path)
    for name, header in CONTRACT.items():
        data = (tmp_path / name).read_bytes()
        assert b"\r\n" not in data, f"{name} must use LF line endings"
        assert data.decode("utf-8").split("\n", 1)[0] == header
    for row in rows(tables, "payments.csv"):
        assert re.fullmatch(r"\d+\.\d{2}", row["amount"])
        assert re.fullmatch(r"\d{4}-\d{2}-01", row["month"])
    for row in rows(tables, "tickets.csv"):
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", row["opened_at"])


def test_check_says_ok_and_catches_another_student(tmp_path, capsys):
    assert gen.main(["--student", "test01", "--customers", "1500", "--out", str(tmp_path)]) == 0
    assert gen.main(["--student", "test01", "--out", str(tmp_path), "--check"]) == 0
    assert capsys.readouterr().out.strip().endswith("OK")
    assert gen.main(["--student", "test02", "--out", str(tmp_path), "--check"]) == 1
    assert "another student id" in capsys.readouterr().out


def test_writing_twice_touches_only_its_own_files(tmp_path):
    (tmp_path / "segments.csv").write_text("customer_id,segment\n", encoding="utf-8")
    for _ in range(2):
        gen.main(["--student", "test01", "--customers", "500", "--out", str(tmp_path)])
    assert sorted(p.name for p in tmp_path.iterdir()) == sorted([*CONTRACT, "segments.csv"])


def test_personal_data_is_obviously_fake(tables):
    for row in rows(tables, "customers.csv"):
        assert row["email"].rsplit("@", 1)[1] in gen.EMAIL_DOMAINS
        assert row["phone"].startswith("+999 ")
        assert row["full_name"].split(" ")[1] in gen.FAKE_SURNAMES


def test_a_paused_customer_can_come_back(tables):
    """Pausing is not leaving: some paused rows are followed by a new row for the same customer."""
    subs = rows(tables, "subscriptions.csv")
    statuses = Counter(row["status"] for row in subs)
    assert all(statuses[status] > 0 for status in gen.STATUSES)
    came_back = [a for a, b in itertools.pairwise(subs)
                 if a["status"] == "paused" and a["customer_id"] == b["customer_id"]]
    assert came_back
    for a in came_back:
        assert a["end_date"] and a["cancel_reason"] == ""
    for row in subs:
        assert (row["cancel_reason"] == "") or row["status"] == "cancelled"
        assert (row["end_date"] == "") == (row["status"] == "active")
