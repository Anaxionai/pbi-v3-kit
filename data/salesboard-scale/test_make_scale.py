"""Tests for make_scale.py, on a small run (20,000 lines instead of 10 million).

Run them from the kit folder (about one minute):

    uv run --no-project --with pytest python -m pytest data/salesboard-scale

The tests start the generator the way a student does (`uv run make_scale.py ...`), so
uv must be on the PATH. They need online_retail_II.csv: the default place
(~/pbi-data/retail/online_retail_II.csv), or set PBI_RETAIL_CSV to its path.
They read the Parquet files through DuckDB in a second `uv run`, because this test
file uses only the standard library and pytest.
"""

import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "make_scale.py"
ROWS = 20_000
SOURCE = Path(os.environ.get("PBI_RETAIL_CSV", Path.home() / "pbi-data" / "retail" / "online_retail_II.csv"))
DUCKDB = "duckdb==2.0.1"   # the same version as the generator's header

FACT_COLUMNS = [
    "invoice_no", "line_no", "line_guid", "sold_at", "date_key", "ship_date_key",
    "product_key", "customer_key", "stock_code", "description", "category", "country",
    "region", "quantity", "unit_price", "amount", "is_cancellation", "line_note",
]
DIM_COLUMNS = {
    "dim_date": ["date_key", "full_date", "year", "month", "month_name", "quarter",
                 "fiscal_year", "fiscal_month", "is_holiday"],
    "dim_product": ["product_key", "stock_code", "description", "category"],
    "dim_customer": ["customer_key", "customer_id", "country", "region",
                     "valid_from", "valid_to", "is_current"],
}

pytestmark = pytest.mark.skipif(not SOURCE.exists(), reason=f"no Online Retail II file at {SOURCE}")


def run_script(*args: str) -> subprocess.CompletedProcess:
    """Run make_scale.py with uv, as a student does."""
    return subprocess.run(["uv", "run", "--quiet", str(SCRIPT), *args],
                          capture_output=True, text=True, encoding="utf-8", check=False)


def make(folder: Path, student: str) -> subprocess.CompletedProcess:
    result = run_script("--student", student, "--rows", str(ROWS), "--source", str(SOURCE), "--out", str(folder))
    assert result.returncode == 0, result.stdout + result.stderr
    return result


def query(folder: Path, sql: str) -> list:
    """Run one DuckDB query over the files in `folder` and return its rows."""
    code = (
        "import duckdb, json, sys\n"
        "d = sys.argv[1]\n"
        "con = duckdb.connect()\n"
        "con.execute(f\"CREATE VIEW fact_sales AS SELECT * FROM read_parquet('{d}/fact_sales/part-*.parquet')\")\n"
        "for t in ['dim_date', 'dim_product', 'dim_customer']:\n"
        "    con.execute(f\"CREATE VIEW {t} AS SELECT * FROM read_parquet('{d}/{t}.parquet')\")\n"
        "print(json.dumps(con.execute(sys.argv[2]).fetchall(), default=str))\n"
    )
    result = subprocess.run(["uv", "run", "--quiet", "--no-project", "--python", "3.12", "--with", DUCKDB,
                             "python", "-c", code, folder.resolve().as_posix(), sql],
                            capture_output=True, text=True, encoding="utf-8", check=False)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def hashes(folder: Path) -> dict[str, str]:
    """SHA-256 of every file the generator wrote, by its path inside `folder`."""
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(folder.rglob("*.parquet"))}


def total_amount(output: str) -> str:
    return re.search(r"total amount ([\d,.-]+)", output).group(1)


@pytest.fixture(scope="module")
def runs(tmp_path_factory):
    """asha01 twice and ravi02 once."""
    base = tmp_path_factory.mktemp("scale")
    return {
        "a": (base / "a", make(base / "a", "asha01")),
        "a_again": (base / "a_again", make(base / "a_again", "asha01")),
        "b": (base / "b", make(base / "b", "ravi02")),
    }


def test_same_student_gives_identical_files(runs):
    first, second = hashes(runs["a"][0]), hashes(runs["a_again"][0])
    assert list(first) == ["dim_customer.parquet", "dim_date.parquet", "dim_product.parquet",
                           "fact_sales/part-000.parquet"]
    assert first == second


def test_other_student_gives_other_numbers(runs):
    assert hashes(runs["a"][0])["fact_sales/part-000.parquet"] != hashes(runs["b"][0])["fact_sales/part-000.parquet"]
    assert total_amount(runs["a"][1].stdout) != total_amount(runs["b"][1].stdout)


def test_output_prints_files_and_check(runs):
    out = runs["a"][1].stdout
    assert "Wrote fact_sales/part-000.parquet: 20,000 rows" in out
    assert f"OK: {ROWS:,} lines in 1 files" in out
    assert re.search(r"Finished in \d+ seconds", out)


def test_column_contract(runs):
    folder = runs["a"][0]
    for table, columns in [("fact_sales", FACT_COLUMNS), *DIM_COLUMNS.items()]:
        found = [row[0] for row in query(folder, f"DESCRIBE {table}")]
        assert found == columns, table
    types = dict(query(folder, "SELECT column_name, column_type FROM (DESCRIBE fact_sales)"))
    assert types["date_key"] == "INTEGER" and types["amount"] == "DOUBLE" and types["sold_at"] == "TIMESTAMP"
    assert query(folder, "SELECT count(*) FROM dim_customer WHERE customer_key = -1") == [[1]]


def test_check_option(runs):
    folder = runs["b"][0]
    good = run_script("--student", "ravi02", "--rows", str(ROWS), "--out", str(folder), "--check")
    assert good.returncode == 0 and good.stdout.startswith("OK")
    wrong = run_script("--student", "ravi02", "--rows", str(ROWS + 1), "--out", str(folder), "--check")
    assert wrong.returncode == 1 and wrong.stdout.startswith("Problem")


def test_planted_detail_columns(runs):
    """The detail columns are as described: amounts carry six decimals, yet round to the same total."""
    folder = runs["a"][0]
    (rows, not_pence, total, rounded_total, guids, same_day), = query(folder, """
        SELECT count(*),
               count(*) FILTER (amount <> round(amount, 2)),
               round(sum(amount), 2), round(sum(round(amount, 2)), 2),
               count(DISTINCT line_guid),
               count(*) FILTER (strftime(sold_at, '%Y%m%d')::INTEGER = date_key)
        FROM fact_sales
    """)
    assert rows == ROWS
    assert not_pence > ROWS * 0.9          # almost every amount has more than 2 decimals
    assert total == rounded_total          # rounding each line keeps the total
    assert guids == ROWS                   # one id per line
    assert same_day == ROWS                # sold_at always falls on date_key's day


def test_second_run_replaces_old_parts(tmp_path):
    """A smaller second run into the same folder leaves no fact files from the first run."""
    folder = tmp_path / "out"
    old = folder / "fact_sales" / "part-007.parquet"
    old.parent.mkdir(parents=True)
    old.write_bytes(b"left over from an earlier, bigger run")
    make(folder, "asha01")
    assert sorted(p.name for p in (folder / "fact_sales").iterdir()) == ["part-000.parquet"]


def test_help_and_bad_options():
    help_text = run_script("--help").stdout
    for option in ("--student", "--rows", "--profile", "--out", "--source", "--check"):
        assert option in help_text
    assert run_script("--student", "x", "--rows", "10").returncode == 2
    assert run_script("--student", "x", "--rows", "5000", "--profile", "8gb").returncode == 2
