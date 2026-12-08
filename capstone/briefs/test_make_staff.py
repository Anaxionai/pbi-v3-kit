"""Tests for make_staff.py.

Run them from the kit folder (about 90 seconds):

    uv run --no-project --python 3.12 --with pytest python -m pytest capstone/briefs -q
"""

import csv
import io
import random
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

import make_staff as gen
import pytest

HERE = Path(__file__).parent
SCRIPT = HERE / "make_staff.py"

# The column contract that staff-turnover.md promises.
CONTRACT = {
    "staff.csv": "staff_id,hire_date,leave_date,leave_reason,department,site,job_level,manager_id,contract,age_band,pay_band",
    "departments.csv": "department_id,department,function,replacement_cost",
    "sites.csv": "site_id,site,site_type,opened",
    "headcount_monthly.csv": "month_start,site,department,headcount_end,hires,leavers",
    "promotions.csv": "staff_id,promotion_date,from_level,to_level",
    "survey.csv": "survey_year,staff_id,engagement,manager_support,workload",
    "exit_interviews.csv": "staff_id,leave_date,interview_date,main_reason,would_recommend",
}


@pytest.fixture(scope="module")
def made():
    return gen.generate("test01")


def read(tables, name):
    return list(csv.DictReader(io.StringIO(gen.to_csv_text(name, tables[name]))))


def test_headers_match_the_brief(made):
    tables, _ = made
    for name, header in CONTRACT.items():
        assert gen.to_csv_text(name, tables[name]).splitlines()[0] == header


def test_same_student_gives_identical_files(tmp_path):
    first, second = tmp_path / "a", tmp_path / "b"
    for folder in (first, second):
        subprocess.run([sys.executable, str(SCRIPT), "--student", "test01", "--out", str(folder)],
                       check=True, capture_output=True, text=True)
    for name in CONTRACT:
        data = (first / name).read_bytes()
        assert data == (second / name).read_bytes(), name
        assert b"\r\n" not in data, name


def test_student_id_ignores_case_and_spaces():
    assert gen.seed_for(" Test01 ") == gen.seed_for("test01")
    assert gen.seed_for("test01") != gen.seed_for("test02")


def test_planted_export_problems_are_there(made):
    tables, story = made
    staff = read(tables, "staff.csv")
    assert sum(1 for r in staff if r["leave_date"] and r["leave_date"] < r["hire_date"]) == 6
    rows = Counter(tuple(r.values()) for r in staff)
    assert sum(n - 1 for n in rows.values() if n > 1) == 5
    spellings = {v for values in gen.SPELLINGS.values() for v in values}
    assert any(r["department"] in spellings for r in staff)
    assert story.extras["blank_reasons"] == sum(1 for r in staff if r["leave_date"] and r["leave_reason"] == "")
    spells = Counter(r["staff_id"] for r in {tuple(r.values()): r for r in staff}.values())
    assert sum(1 for n in spells.values() if n > 1) == story.extras["rehires"]


def test_keys_join(made):
    tables, _ = made
    staff_ids = {r["staff_id"] for r in read(tables, "staff.csv")}
    for name in ("promotions.csv", "survey.csv", "exit_interviews.csv"):
        assert {r["staff_id"] for r in read(tables, name)} <= staff_ids, name
    managers = {r["manager_id"] for r in read(tables, "staff.csv") if r["manager_id"]}
    assert managers <= staff_ids
    sites = {r["site"] for r in read(tables, "sites.csv")}
    assert {r["site"] for r in read(tables, "staff.csv")} == sites
    departments = {r["department"] for r in read(tables, "departments.csv")}
    fix = {variant: name for name, variants in gen.SPELLINGS.items() for variant in variants}
    assert {fix.get(r["department"], r["department"]) for r in read(tables, "staff.csv")} == departments


def test_hr_report_matches_the_true_dates():
    rng = random.Random(gen.seed_for("test01"))
    story = gen.make_story(rng)
    spells, _ = gen.simulate(rng, story)
    tables, _ = gen.generate("test01")
    june = [r for r in tables["headcount_monthly.csv"] if r["month_start"] == date(2026, 6, 1)]
    true = sum(1 for p in spells if p.hire <= date(2026, 6, 30) and (p.leave is None or p.leave >= date(2026, 6, 30)))
    assert sum(r["headcount_end"] for r in june) == true
    assert sum(r["leavers"] for r in tables["headcount_monthly.csv"]) == sum(
        1 for p in spells if p.leave and gen.START <= p.leave <= gen.END)


def test_the_story_shows_in_the_data():
    """New starters at the planted hub leave faster after the shift change than at the other hubs."""
    rng = random.Random(gen.seed_for("test01"))
    story = gen.make_story(rng)
    spells, _ = gen.simulate(rng, story)

    def early_share(site):
        hires = [p for p in spells if p.site == site and story.shift_change <= p.hire < date(2025, 12, 1) and p.level < 3]
        return sum(1 for p in hires if p.leave and (p.leave - p.hire).days <= 182) / len(hires)

    others = [early_share(h) for h in gen.HUBS if h != story.hot_site]
    assert early_share(story.hot_site) > 1.4 * max(others)


def test_check_passes_and_catches_an_edit(tmp_path):
    out = tmp_path / "out"
    subprocess.run([sys.executable, str(SCRIPT), "--student", "test01", "--out", str(out)],
                   check=True, capture_output=True, text=True)
    ok = subprocess.run([sys.executable, str(SCRIPT), "--student", "test01", "--out", str(out), "--check"],
                        capture_output=True, text=True)
    assert ok.returncode == 0 and ok.stdout.startswith("OK:")
    other = subprocess.run([sys.executable, str(SCRIPT), "--student", "test02", "--out", str(out), "--check"],
                           capture_output=True, text=True)
    assert other.returncode == 1 and "another student id" in other.stdout
