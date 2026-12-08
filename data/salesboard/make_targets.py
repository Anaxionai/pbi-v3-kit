#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["openpyxl>=3.1"]
# ///
"""Make your own monthly sales targets for SalesBoard (P4): a wide Excel sheet and a long CSV file.

Run it in Git Bash, after get_retail.py (about 30 seconds):

    uv run ~/pbi-kit/data/salesboard/make_targets.py --student <your-id>

<your-id> is your GitHub username in lower case. It writes two files into ~/pbi-data/salesboard/
(--out changes the folder):

  targets.xlsx  sheet "Targets": column A "Country", then one column per month headed as text,
                "2010-01" ... "2011-12" (24 months), then "Total" (the row's sum). One row per
                country, then a last row "Total" (each column's sum). Whole pounds.
  targets.csv   the same targets in long form for SQL Server: country,month_start,target
                (month_start is the first day of the month, yyyy-mm-dd), no total rows.

The targets are set for sales to NAMED customers (lines with a Customer ID): each one is near
that country's real sales to named customers in that month, a little above or below. Sales with
no customer ID have no target. The same --student always gives the same targets.

Check files you already have, without writing anything:

    uv run ~/pbi-kit/data/salesboard/make_targets.py --student <your-id> --check

The data is UCI Online Retail II (CC BY 4.0); the targets themselves are made up by the kit.
"""

import argparse
import csv
import datetime as dt
import hashlib
import random
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

DEFAULT_SOURCE = "~/pbi-data/retail/online_retail_II.csv"
DEFAULT_OUT = "~/pbi-data/salesboard"
SEED_PREFIX = "pbi-v3/salesboard-targets/v1/"
MONTHS = [f"{year}-{month:02d}" for year in (2010, 2011) for month in range(1, 13)]
OVERLAP_START = "2010-12-01"      # the first sheet repeats the second sheet from this day
FIRST_SHEET = "Year 2009-2010"
SHEET = "Targets"


def seed_for(student: str) -> int:
    """The same id gives the same number on every computer and Python version."""
    key = SEED_PREFIX + student.strip().lower()
    return int.from_bytes(hashlib.sha256(key.encode("utf-8")).digest()[:8], "big")


def whole_pounds(value: Decimal) -> int:
    return int(value.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def named_sales(source: Path) -> dict[str, dict[str, Decimal]]:
    """Sales to named customers by country and month, 2010 and 2011, the overlap week once."""
    sales: dict[str, dict[str, Decimal]] = {}
    with source.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        needed = {"InvoiceDate", "Quantity", "Price", "Customer ID", "Country", "Sheet"}
        if reader.fieldnames is None or not needed <= set(reader.fieldnames):
            sys.exit(f"{source.as_posix()} does not have the columns get_retail.py writes. Run get_retail.py again.")
        for row in reader:
            stamp = row["InvoiceDate"]
            month = stamp[:7]
            if month < MONTHS[0] or not row["Customer ID"]:
                continue
            if row["Sheet"] == FIRST_SHEET and stamp >= OVERLAP_START:
                continue  # the same line is in the second sheet
            by_month = sales.setdefault(row["Country"], {})
            by_month[month] = by_month.get(month, Decimal(0)) + Decimal(row["Quantity"]) * Decimal(row["Price"])
    return sales


def make_targets(student: str, sales: dict[str, dict[str, Decimal]]) -> dict[str, dict[str, int]]:
    """One whole-pound target per country and month, near the real sales to named customers.

    Each country gets its own ambition (from 5% below to 12% above its sales), and each month
    a little noise on top, so a few months beat the target and others miss it. A month with no
    sales (or more returns than sales) gets a target of 0.
    """
    rng = random.Random(seed_for(student))
    targets: dict[str, dict[str, int]] = {}
    for country in sorted(sales):
        ambition = rng.uniform(0.95, 1.12)
        row = {}
        for month in MONTHS:
            noise = rng.uniform(0.92, 1.08)  # drawn for every month, so the order never shifts
            actual = sales[country].get(month, Decimal(0))
            row[month] = max(0, whole_pounds(actual * Decimal(str(round(ambition * noise, 6)))))
        targets[country] = row
    return targets


def write_xlsx(path: Path, targets: dict[str, dict[str, int]]) -> None:
    # imported here, so that --help works without openpyxl
    from openpyxl import Workbook
    from openpyxl.styles import Font

    book = Workbook()
    sheet = book.active
    sheet.title = SHEET
    sheet.append(["Country"] + MONTHS + ["Total"])   # month headers are text, such as "2010-01"
    for country, row in targets.items():
        values = [row[m] for m in MONTHS]
        sheet.append([country] + values + [sum(values)])
    column_totals = [sum(row[m] for row in targets.values()) for m in MONTHS]
    sheet.append(["Total"] + column_totals + [sum(column_totals)])
    # Totals are written as numbers, not formulas, so every tool reads the same value.
    for cell in sheet[1] + sheet[sheet.max_row]:
        cell.font = Font(bold=True)
    for cells in sheet.iter_rows(min_row=2, min_col=2):
        for cell in cells:
            cell.number_format = "#,##0"
    sheet.column_dimensions["A"].width = 22
    sheet.freeze_panes = "B2"
    fixed = dt.datetime(2026, 11, 26)          # the same file properties on every run
    book.properties.created = fixed
    book.properties.modified = fixed
    part = path.with_name(path.name + ".part")
    book.save(part)
    part.replace(path)


def write_csv(path: Path, targets: dict[str, dict[str, int]]) -> None:
    part = path.with_name(path.name + ".part")
    with part.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["country", "month_start", "target"])
        for country, row in targets.items():
            for month in MONTHS:
                writer.writerow([country, f"{month}-01", row[month]])
    part.replace(path)


def fiscal_totals(targets: dict[str, dict[str, int]]) -> dict[str, int]:
    """Totals by fiscal year (April to March, named by the year it ends)."""
    totals: dict[str, int] = {}
    for row in targets.values():
        for month, value in row.items():
            year, mon = int(month[:4]), int(month[5:])
            name = f"FY{year + 1 if mon >= 4 else year}"
            totals[name] = totals.get(name, 0) + value
    return dict(sorted(totals.items()))


def check(out: Path) -> int:
    """Read both files back and check that they agree with each other and with their totals."""
    from openpyxl import load_workbook

    xlsx, long_csv = out / "targets.xlsx", out / "targets.csv"
    for path in (xlsx, long_csv):
        if not path.exists():
            print(f"MISSING {path.as_posix()}. Run the script without --check first.")
            return 1
    rows = list(load_workbook(xlsx, read_only=True, data_only=True)[SHEET].iter_rows(values_only=True))
    problems = []
    if list(rows[0]) != ["Country"] + MONTHS + ["Total"]:
        problems.append("the header row of targets.xlsx is not Country, 2010-01 ... 2011-12, Total")
    body, total_row = rows[1:-1], rows[-1]
    for row in body:
        if sum(row[1:-1]) != row[-1]:
            problems.append(f"the Total of {row[0]} is not the sum of its months")
    for i in range(1, len(rows[0])):
        if sum(row[i] for row in body) != total_row[i]:
            problems.append(f"the Total row is wrong in column {rows[0][i]}")
    with long_csv.open(newline="", encoding="utf-8") as handle:
        pairs = {(r["country"], r["month_start"][:7]): int(r["target"]) for r in csv.DictReader(handle)}
    wide = {(row[0], MONTHS[i]): row[i + 1] for row in body for i in range(len(MONTHS))}
    if pairs != wide:
        problems.append("targets.csv and targets.xlsx do not hold the same targets")
    print(f"targets.xlsx: {len(body)} countries x {len(MONTHS)} months, grand total {total_row[-1]:,}")
    print(f"targets.csv: {len(pairs)} rows")
    if problems:
        print("Problems:\n  " + "\n  ".join(problems[:5]) + "\nRun the script again without --check.")
        return 1
    print("Check: OK")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Make your own monthly sales targets for SalesBoard (P4).")
    parser.add_argument("--student", required=True, help="your GitHub username in lower case")
    parser.add_argument("--source", default=DEFAULT_SOURCE,
                        help=f"the file get_retail.py wrote (default: {DEFAULT_SOURCE})")
    parser.add_argument("--out", default=DEFAULT_OUT, help=f"folder for the two files (default: {DEFAULT_OUT})")
    parser.add_argument("--check", action="store_true", help="only check the files already in --out")
    args = parser.parse_args(argv)
    student = args.student.strip().lower()
    if not student:
        parser.error("--student must not be empty. Use your GitHub username.")
    out = Path(args.out).expanduser()
    if args.check:
        return check(out)

    source = Path(args.source).expanduser()
    if not source.exists():
        sys.exit(f"{source.as_posix()} not found. Download it first with\n"
                 "  uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail\n"
                 "or name your copy with --source <path>.")
    targets = make_targets(student, named_sales(source))
    out.mkdir(parents=True, exist_ok=True)
    write_xlsx(out / "targets.xlsx", targets)
    write_csv(out / "targets.csv", targets)
    grand = sum(sum(row.values()) for row in targets.values())
    print(f"Wrote {(out / 'targets.xlsx').as_posix()}: {len(targets)} countries x {len(MONTHS)} months")
    print(f"Wrote {(out / 'targets.csv').as_posix()}: {len(targets) * len(MONTHS)} rows")
    print(f"Grand total: {grand:,} (the bottom-right cell of the sheet)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
