"""Tests for make_experiment.py.

Run them from the folder above kit/ (or from the kit folder, with data/splittest):

    uv run --no-project --with pytest python -m pytest kit/data/splittest

They use small runs (--users 3000 --shop-orders 2000), so they take seconds.
"""

import csv
import hashlib
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import pytest

HERE = Path(__file__).parent
SCRIPT = HERE / "make_experiment.py"
sys.path.insert(0, str(HERE))

import make_experiment as gen  # noqa: E402

SMALL = ["--users", "3000", "--shop-orders", "2000"]


def run(out: Path, *args: str) -> subprocess.CompletedProcess:
    """Run the script the way a student does."""
    return subprocess.run([sys.executable, str(SCRIPT), *args, "--out", str(out)],
                          capture_output=True, text=True, encoding="utf-8")


def hashes(folder: Path) -> dict[str, str]:
    return {name: hashlib.sha256((folder / name).read_bytes()).hexdigest() for name in gen.FILE_NAMES}


def rows(folder: Path, name: str) -> list[dict[str, str]]:
    with (folder / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


@pytest.fixture(scope="module")
def small(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("small")
    result = run(out, "--student", "test-one", *SMALL)
    assert result.returncode == 0, result.stdout + result.stderr
    return out


def test_same_student_gives_identical_files(small, tmp_path):
    assert run(tmp_path, "--student", "test-one", *SMALL).returncode == 0
    assert hashes(tmp_path) == hashes(small)


def test_id_ignores_capitals_and_spaces(small, tmp_path):
    assert run(tmp_path, "--student", " Test-One ", *SMALL).returncode == 0
    assert hashes(tmp_path) == hashes(small)


def test_another_student_gets_other_numbers(small, tmp_path):
    assert run(tmp_path, "--student", "test-two", *SMALL).returncode == 0
    mine, theirs = hashes(small), hashes(tmp_path)
    assert all(mine[name] != theirs[name] for name in gen.FILE_NAMES)


def test_plans_differ_between_students():
    plans = [gen.make_plan(f"student{i:02d}") for i in range(60)]
    assert len({p.true_effect for p in plans}) >= 15
    assert {p.trap for p in plans} == set(gen.TRAPS)
    assert min(p.true_effect for p in plans) < 0 < max(p.true_effect for p in plans)
    assert all(40_000 <= p.users <= 80_000 for p in plans)


def test_files_follow_the_contract(small):
    for name, header in gen.HEADERS.items():
        data = (small / name).read_bytes()
        assert not data.startswith(b"\xef\xbb\xbf"), name
        assert b"\r" not in data, name
        assert data.decode("utf-8").split("\n", 1)[0] == ",".join(header), name

    users = rows(small, "users.csv")
    ids = {u["user_id"] for u in users}
    assert len(ids) == len(users) <= 3000
    for u in users:
        date.fromisoformat(u["signup_date"])
        assert u["device"] in gen.DEVICES
        assert u["country_region"] in gen.REGIONS
        assert u["is_returning"] in ("true", "false")
        assert float(u["last_month_spend"]) >= 0
        if u["is_returning"] == "false":
            assert u["last_month_spend"] == "0.00"

    assignments = rows(small, "assignments.csv")
    assert {a["user_id"] for a in assignments} == ids and len(assignments) == len(ids)
    assigned = {}
    for a in assignments:
        assert a["variant"] in ("A", "B")
        at = datetime.fromisoformat(a["assigned_at"])
        assert gen.TEST_START <= at < gen.TEST_END
        assigned[a["user_id"]] = at

    orders = rows(small, "orders.csv")
    assert len({o["order_id"] for o in orders}) == len(orders) > 0
    for o in orders:
        assert o["user_id"] in ids
        assert datetime.fromisoformat(o["ordered_at"]) > assigned[o["user_id"]]
        assert float(o["order_value"]) > 0 and len(o["order_value"].split(".")[1]) == 2
        assert o["refunded"] in ("true", "false")

    events = rows(small, "events.csv")
    last = gen.TEST_END + timedelta(days=gen.FOLLOW_UP_DAYS + 1)
    names = set()
    for e in events:
        assert e["user_id"] in ids
        assert assigned[e["user_id"]] <= datetime.fromisoformat(e["event_time"]) < last
        names.add(e["event_name"])
        if e["event_name"] == "checkout_view":
            assert int(e["page_load_ms"]) > 0
        else:
            assert e["page_load_ms"] == ""
    assert names == {"checkout_view", "purchase", "refund", "support_contact"}
    assert sum(1 for e in events if e["event_name"] == "purchase") == len(orders)
    assert sum(1 for e in events if e["event_name"] == "refund") == sum(o["refunded"] == "true" for o in orders)
    assert {e["user_id"] for e in events if e["event_name"] == "checkout_view"} == ids

    shop = rows(small, "shop_orders.csv")
    assert len(shop) == 2000 and len({s["order_id"] for s in shop}) == 2000
    for s in shop:
        assert s["store"] in gen.STORES and s["channel"] in gen.CHANNELS and s["segment"] in gen.SEGMENTS
        assert date(2025, 10, 1) <= datetime.fromisoformat(s["ordered_at"]).date() <= date(2026, 9, 30)
        assert float(s["order_value"]) > 0


def test_week1_channel_flips_the_shop_comparison(small):
    """Planted for week 1: the shop that looks ahead overall is behind in each channel."""
    shop = rows(small, "shop_orders.csv")

    def mean(keep) -> float:
        values = [float(s["order_value"]) for s in shop if keep(s)]
        return sum(values) / len(values)

    overall = {store: mean(lambda s, st=store: s["store"] == st) for store in gen.STORES}
    ahead = max(overall, key=overall.get)
    behind = min(overall, key=overall.get)
    for channel in gen.CHANNELS:
        assert mean(lambda s: s["store"] == ahead and s["channel"] == channel) < \
               mean(lambda s: s["store"] == behind and s["channel"] == channel), channel


def test_week1_has_a_few_very_large_orders_in_one_week(small):
    shop = rows(small, "shop_orders.csv")
    big = [s for s in shop if float(s["order_value"]) >= gen.BULK_LOW / 2]
    assert 1 <= len(big) <= 14
    days = {datetime.fromisoformat(s["ordered_at"]).date() for s in big}
    assert max(days) - min(days) <= timedelta(days=6)


def test_check_says_ok_and_finds_an_edit(small, tmp_path):
    result = run(small, "--student", "test-one", *SMALL, "--check")
    assert result.returncode == 0 and result.stdout.strip() == "OK"

    for name in gen.FILE_NAMES:
        (tmp_path / name).write_bytes((small / name).read_bytes())
    orders = (tmp_path / "orders.csv").read_text(encoding="utf-8").split("\n")
    orders.pop(5)  # delete one order
    (tmp_path / "orders.csv").write_bytes("\n".join(orders).encode("utf-8"))
    result = run(tmp_path, "--student", "test-one", *SMALL, "--check")
    assert result.returncode == 1 and result.stdout.startswith("Problem: orders.csv")


def test_running_twice_touches_only_its_own_files(tmp_path):
    notes = tmp_path / "my-notes.txt"
    notes.write_text("keep me", encoding="utf-8")
    for _ in range(2):
        assert run(tmp_path, "--student", "test-one", *SMALL).returncode == 0
    assert notes.read_text(encoding="utf-8") == "keep me"
    assert sorted(p.name for p in tmp_path.iterdir()) == sorted([*gen.FILE_NAMES, "my-notes.txt"])


def test_help_explains_every_option(tmp_path):
    result = subprocess.run([sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True)
    for option in ("--student", "--out", "--check", "--users", "--shop-orders"):
        assert option in result.stdout


def test_bad_student_id_is_refused(tmp_path):
    result = run(tmp_path, "--student", "not an id!", *SMALL)
    assert result.returncode != 0 and "GitHub username" in result.stderr
    assert not any(tmp_path.iterdir())
