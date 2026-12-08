#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Cut twelve raw monthly sales files from Online Retail II, for SalesBoard (P4 and P11).

Run it in Git Bash, after get_retail.py (about 30 seconds):

    uv run ~/pbi-kit/data/retail/make_monthly.py

It reads ~/pbi-data/retail/online_retail_II.csv (--source changes it) and writes twelve files,
2010-04.csv ... 2011-03.csv (April 2010 to March 2011), into ~/pbi-data/salesboard/monthly/
(--out changes it). Each file holds every line of the month, the way the shop's export system
wrote it: cancellations included, dates written day first (01/04/2010 07:49).

Check files you already have, without writing anything:

    uv run ~/pbi-kit/data/retail/make_monthly.py --check

For the course team only: --release <folder> writes the same twelve files and a list of them,
files.csv, for the kit's GitHub release "salesboard-monthly" (README.md has the addresses).

The script uses only the Python standard library. Running it twice is safe: it writes the same
files again. The data is UCI Online Retail II (CC BY 4.0); README.md has the credit line.
"""

import argparse
import csv
import datetime as dt
import sys
from decimal import Decimal
from pathlib import Path

DEFAULT_SOURCE = "~/pbi-data/retail/online_retail_II.csv"
DEFAULT_OUT = "~/pbi-data/salesboard/monthly"
MONTHS = ["2010-04", "2010-05", "2010-06", "2010-07", "2010-08", "2010-09",
          "2010-10", "2010-11", "2010-12", "2011-01", "2011-02", "2011-03"]
COLUMNS = ["Invoice", "StockCode", "Description", "Quantity", "InvoiceDate", "Price", "Customer ID", "Country"]
# From January 2011 the export system adds a column, Channel, before Customer ID.
NEW_COLUMN_FROM = "2011-01"
NEW_COLUMNS = ["Invoice", "StockCode", "Description", "Quantity", "InvoiceDate", "Price", "Channel",
               "Customer ID", "Country"]
CHANNEL = "Online"
OVERLAP_START = "2010-12-01"     # the first sheet repeats the second sheet from this day
FIRST_SHEET = "Year 2009-2010"

# What each file must hold: lines (rows below the header) and SUM(Quantity * Price).
# Measured on the published file on 26 November 2026; --check compares with these.
EXPECTED = {
    "2010-04": (34_057, Decimal("590580.43")), "2010-05": (35_323, Decimal("615322.83")),
    "2010-06": (39_983, Decimal("679786.61")), "2010-07": (33_383, Decimal("575236.36")),
    "2010-08": (33_306, Decimal("656776.34")), "2010-09": (42_091, Decimal("853650.43")),
    "2010-10": (59_098, Decimal("1045168.35")), "2010-11": (78_015, Decimal("1422654.64")),
    "2010-12": (42_481, Decimal("748957.02")), "2011-01": (35_147, Decimal("560000.26")),
    "2011-02": (27_707, Decimal("498062.65")), "2011-03": (36_748, Decimal("683267.08")),
}


def day_first(stamp: str) -> str:
    """'2010-04-01 07:49:00' becomes '01/04/2010 07:49' (UK day-first, no seconds)."""
    return dt.datetime.strptime(stamp, "%Y-%m-%d %H:%M:%S").strftime("%d/%m/%Y %H:%M")


def read_months(source: Path) -> dict[str, list[list[str]]]:
    """Every line of the twelve months, in the file's own order, the overlap week once."""
    found: dict[str, list[list[str]]] = {m: [] for m in MONTHS}
    with source.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or not set(COLUMNS + ["Sheet"]) <= set(reader.fieldnames):
            sys.exit(f"{source.as_posix()} does not have the columns get_retail.py writes. "
                     "Run get_retail.py again.")
        for row in reader:
            stamp = row["InvoiceDate"]
            month = stamp[:7]
            if month not in found:
                continue
            if row["Sheet"] == FIRST_SHEET and stamp >= OVERLAP_START:
                continue  # the same line is in the second sheet
            values = {**row, "InvoiceDate": day_first(stamp)}
            columns = NEW_COLUMNS if month >= NEW_COLUMN_FROM else COLUMNS
            found[month].append([CHANNEL if c == "Channel" else values[c] for c in columns])
    for month, rows in found.items():
        if not rows:
            sys.exit(f"{source.as_posix()} has no lines for {month}. Run get_retail.py again.")
    return found


def write_file(path: Path, header: list[str], rows: list[list[str]]) -> None:
    """Write one CSV file: UTF-8 without a byte-order mark, LF line ends, quotes only where needed.

    It writes a .part file first and renames it at the end, so a stopped run never leaves a
    half-written file that looks complete.
    """
    part = path.with_name(path.name + ".part")
    with part.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
    part.replace(path)


def file_numbers(path: Path) -> tuple[int, Decimal, list[str]]:
    """Lines, SUM(Quantity * Price) and the header of one monthly file."""
    lines, total = 0, Decimal(0)
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        quantity, price = header.index("Quantity"), header.index("Price")
        for row in reader:
            lines += 1
            total += Decimal(row[quantity]) * Decimal(row[price])
    return lines, total, header


def check(folder: Path) -> int:
    """Compare the twelve files in folder with the expected lines and totals."""
    problems = 0
    for month in MONTHS:
        path = folder / f"{month}.csv"
        if not path.exists():
            print(f"MISSING {path.as_posix()}")
            problems += 1
            continue
        lines, total, header = file_numbers(path)
        want_lines, want_total = EXPECTED[month]
        want_header = NEW_COLUMNS if month >= NEW_COLUMN_FROM else COLUMNS
        ok = lines == want_lines and round(total, 2) == want_total and header == want_header
        problems += not ok
        print(f"{'ok  ' if ok else 'BAD '} {month}.csv: {lines:,} lines, {round(total, 2):,} "
              f"(expected {want_lines:,}, {want_total:,})")
    if problems:
        print(f"{problems} file(s) differ. Run the script again without --check; if that does not help, "
              "tell your mentor.")
        return 1
    print("Check: OK")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write twelve raw monthly sales files (April 2010 to March 2011) for SalesBoard.")
    parser.add_argument("--source", default=DEFAULT_SOURCE,
                        help=f"the file get_retail.py wrote (default: {DEFAULT_SOURCE})")
    parser.add_argument("--out", default=DEFAULT_OUT,
                        help=f"folder for the twelve files (default: {DEFAULT_OUT})")
    parser.add_argument("--check", action="store_true",
                        help="only check the files already in --out (or --release) and print OK or what differs")
    parser.add_argument("--release", default=None, metavar="FOLDER",
                        help="course team: write the files and files.csv into FOLDER for the kit's release")
    args = parser.parse_args(argv)
    out = Path(args.release or args.out).expanduser()

    if args.check:
        return check(out)

    source = Path(args.source).expanduser()
    if not source.exists():
        sys.exit(f"{source.as_posix()} not found. Download it first with\n"
                 "  uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail\n"
                 "or name your copy with --source <path>.")
    print(f"Reading {source.as_posix()} ...", flush=True)
    data = read_months(source)

    out.mkdir(parents=True, exist_ok=True)
    listing = []
    for month in MONTHS:
        header = NEW_COLUMNS if month >= NEW_COLUMN_FROM else COLUMNS
        path = out / f"{month}.csv"
        write_file(path, header, data[month])
        listing.append([path.name, f"{month}-01", len(data[month])])
        print(f"Wrote {path.as_posix()}: {len(data[month]):,} lines")
    if args.release:
        # The service reads this list on every refresh to know which files exist.
        write_file(out / "files.csv", ["file", "month_start", "lines"], listing)
        print(f"Wrote {(out / 'files.csv').as_posix()}: {len(listing)} files")
    total = sum(len(rows) for rows in data.values())
    print(f"Done: 12 files, {total:,} lines. Check them with: uv run ~/pbi-kit/data/retail/make_monthly.py --check")
    return 0


if __name__ == "__main__":
    sys.exit(main())
