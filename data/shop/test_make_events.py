"""Tests for make_events.py, on a small made-up orders file (so no download is needed).

Run them from the kit folder in Git Bash:

    uv run --no-project --with pytest python -m pytest data/shop
"""

import csv
import itertools
import random
import re
from datetime import date, timedelta
from pathlib import Path

import make_events
import pytest

ROWS = 10_000


@pytest.fixture(scope="module")
def retail(tmp_path_factory) -> Path:
    """A small orders file in the same shape as get_retail.py's online_retail_II.csv."""
    rng = random.Random(7)
    path = tmp_path_factory.mktemp("retail") / "online_retail_II.csv"
    products = [f"{21000 + i}" for i in range(30)] + ["85123A", "84879", "22423B"]
    countries = ["United Kingdom"] * 6 + ["Germany", "France", "EIRE"]
    first, days = date(2009, 12, 1), (date(2011, 12, 9) - date(2009, 12, 1)).days
    rows, invoice = [], 489000

    def order(customer: str, country: str, cancelled: bool = False) -> None:
        nonlocal invoice
        invoice += 1
        day = first + timedelta(days=rng.randrange(days + 1))
        stamp = f"{day.isoformat()} {rng.randrange(7, 19):02d}:{rng.randrange(60):02d}:00"
        number = f"C{invoice}" if cancelled else str(invoice)
        for code in rng.sample(products, rng.randrange(2, 7)):
            quantity = -rng.randrange(1, 12) if cancelled else rng.randrange(1, 25)
            rows.append([number, code, "ITEM", quantity, stamp, "2.95", customer, country])
        rows.append([number, "POST", "POSTAGE", 1, stamp, "18.0", customer, country])

    for n in range(40):
        country = rng.choice(countries)
        for _ in range(rng.randrange(4, 11)):
            order(str(12346 + n), country)
        order(str(12346 + n), country, cancelled=True)
    for _ in range(15):
        order("", "United Kingdom")
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["Invoice", "StockCode", "Description", "Quantity", "InvoiceDate", "Price",
                         "Customer ID", "Country", "Sheet", "SheetRow"])
        for i, row in enumerate(rows):
            writer.writerow(row + ["Year 2009-2010", i + 2])
    return path


def make(retail: Path, folder: Path, student: str = "asha01", *extra: str) -> Path:
    """Run the script the way a student does and return the file it wrote."""
    code = make_events.main(["--student", student, "--out", str(folder), "--retail", str(retail),
                             "--rows", str(ROWS), *extra])
    assert code == 0
    return folder / make_events.OUT_NAME


@pytest.fixture(scope="module")
def events(retail, tmp_path_factory) -> Path:
    return make(retail, tmp_path_factory.mktemp("events"))


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def to_seconds(text: str) -> int:
    day = date.fromisoformat(text[:10]).toordinal() * 86_400
    return day + int(text[11:13]) * 3600 + int(text[14:16]) * 60 + int(text[17:19])


def test_same_student_gives_the_same_bytes(retail, events, tmp_path):
    again = make(retail, tmp_path / "again")
    assert again.read_bytes() == events.read_bytes()


def test_another_student_gets_other_data(retail, events, tmp_path):
    other = make(retail, tmp_path / "other", "ravi02")
    assert other.read_bytes() != events.read_bytes()


def test_column_contract(events):
    raw = events.read_bytes()
    assert b"\r\n" not in raw
    rows = read_rows(events)
    assert list(rows[0]) == make_events.HEADER
    sessions: dict[str, tuple] = {}
    for row in rows:
        assert row["event_id"].isdigit() and row["session_id"].isdigit()
        assert row["customer_id"] == "" or row["customer_id"].isdigit()
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", row["event_time"])
        assert "2009-12-01T00:00:00" <= row["event_time"] <= "2011-12-09T23:59:59"
        assert row["event_name"] in make_events.STEPS
        assert (row["stock_code"] == "") == (row["event_name"] in make_events.CART_STEPS)
        assert row["device"] in make_events.DEVICES
        assert row["traffic_source"] in make_events.SOURCES
        assert row["country"]
        who = (row["customer_id"], row["device"], row["country"], row["traffic_source"])
        assert sessions.setdefault(row["session_id"], who) == who   # one visitor per session
    times = [row["event_time"] for row in rows]
    assert times == sorted(times)


def funnel(rows) -> list[int]:
    reached: dict[str, set[str]] = {name: set() for name in make_events.STEPS}
    for row in rows:
        reached[row["event_name"]].add(row["session_id"])
    return [len(reached[name]) for name in make_events.STEPS]


def test_biggest_drop_is_the_students_weak_step(retail, events, tmp_path):
    for student, path in (("asha01", events), ("ravi02", make(retail, tmp_path / "b", "ravi02"))):
        counts = funnel(read_rows(path))
        rates = [counts[k + 1] / counts[k] for k in range(4)]
        planted = make_events.student_settings(student).step_rates
        assert min(range(4), key=lambda k: rates[k]) == min(range(4), key=lambda k: planted[k])
        assert all(abs(rates[k] - planted[k]) < 0.05 for k in range(4))


def test_duplicates_and_orphans_are_there(retail, events):
    rows = read_rows(events)
    ids = [row["event_id"] for row in rows]
    assert 0 < len(ids) - len(set(ids)) < 0.005 * len(ids)
    with retail.open(encoding="utf-8", newline="") as handle:
        known = {row["Customer ID"] for row in csv.DictReader(handle)}
    orphans = {row["customer_id"] for row in rows if row["customer_id"] and row["customer_id"] not in known}
    assert len(orphans) >= 3


def test_purchases_line_up_with_orders(retail, events):
    with retail.open(encoding="utf-8", newline="") as handle:
        order_days = {(row["Customer ID"], row["InvoiceDate"][:10]) for row in csv.DictReader(handle)
                      if row["Customer ID"] and not row["Invoice"].startswith("C")}
    known = {customer for customer, _ in order_days}
    bought = [(row["customer_id"], row["event_time"][:10]) for row in read_rows(events)
              if row["event_name"] == "purchase" and row["customer_id"] in known]
    assert bought and all(pair in order_days for pair in bought)


def test_thirty_minute_rule_rebuilds_the_sessions(events):
    by_customer: dict[str, list[tuple[int, str]]] = {}
    for row in read_rows(events):
        if row["customer_id"]:
            by_customer.setdefault(row["customer_id"], []).append((to_seconds(row["event_time"]), row["session_id"]))
    for moments in by_customer.values():
        moments.sort()
        for (before, first), (after, second) in itertools.pairwise(moments):
            new_session = after - before > 30 * 60
            assert new_session == (first != second)


def test_check_says_ok_and_finds_an_edit(retail, events, tmp_path, capsys):
    folder = events.parent
    args = ["--student", "asha01", "--out", str(folder), "--retail", str(retail), "--rows", str(ROWS)]
    assert make_events.main([*args, "--check"]) == 0
    assert "OK" in capsys.readouterr().out
    edited = tmp_path / "edited"
    edited.mkdir()
    lines = events.read_text(encoding="utf-8").splitlines(keepends=True)
    lines[10] = "9" + lines[10]          # a different event_id on line 11
    (edited / make_events.OUT_NAME).write_text("".join(lines), encoding="utf-8", newline="\n")
    args[3] = str(edited)
    assert make_events.main([*args, "--check"]) == 1
    assert "Line 11" in capsys.readouterr().out


def test_sample_writes_200_rows(retail, tmp_path):
    sample = tmp_path / "sample.csv"
    assert make_events.main(["--student", "asha01", "--retail", str(retail), "--rows", str(ROWS),
                             "--out", str(tmp_path / "unused"), "--sample", str(sample)]) == 0
    assert len(sample.read_text(encoding="utf-8").splitlines()) == 201
    assert not (tmp_path / "unused").exists()


def test_missing_orders_file_explains_what_to_do(tmp_path):
    with pytest.raises(SystemExit) as stop:
        make_events.main(["--student", "asha01", "--retail", str(tmp_path / "nothing.csv"),
                          "--out", str(tmp_path)])
    assert "get_retail.py" in str(stop.value.code)
