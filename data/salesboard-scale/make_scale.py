#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["duckdb==2.0.1"]
# ///
"""Make SalesBoard at scale (P13): the SalesBoard star with millions of sales lines.

SalesBoard so far was built on Online Retail II: about one million order lines.
This script makes a much bigger copy of the same shop, so that you can measure how
big a Power BI model gets and how to make it smaller and faster. The products,
prices, countries and seasons come from Online Retail II; the customers, invoices
and lines are made up (synthetic) by this script, and there are many more of them.

Run it in Git Bash (about 1 to 3 minutes for 10 million rows):

    uv run ~/pbi-kit/data/salesboard-scale/make_scale.py --student <your-id>

On a laptop with 8 GB of memory, make 2 million rows instead:

    uv run ~/pbi-kit/data/salesboard-scale/make_scale.py --student <your-id> --profile 8gb

<your-id> is your GitHub username in lower case. The same id always gives exactly
the same files. The script needs the Online Retail II file you downloaded in P2
(~/pbi-data/retail/online_retail_II.csv). It writes Parquet files (a compressed
column format that Power BI reads) into ~/pbi-data/salesboard-scale/:

    fact_sales/part-000.parquet, part-001.parquet, ...   one row per invoice line
    dim_date.parquet  dim_product.parquet  dim_customer.parquet

README.md in this folder explains every file and column.

How it works: everything is done with SQL inside DuckDB, which is fast and writes
Parquet itself. Random numbers come from DuckDB's hash() of the row number and a
seed made from your id, so they are the same on every run and every computer.

Source of the products, prices, countries and seasons: Chen, D. (2012). Online
Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D
Licence: CC BY 4.0. The generated files are synthetic and ship under the kit's MIT licence.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import random
import shutil
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

import duckdb

# ---------------------------------------------------------------------------
# The contract: sizes, file names and columns
# ---------------------------------------------------------------------------

DEFAULT_ROWS = 10_000_000
PROFILES = {"8gb": 2_000_000}          # --profile 8gb makes 2 million rows
DEFAULT_OUT = Path.home() / "pbi-data" / "salesboard-scale"
DEFAULT_SOURCE = Path.home() / "pbi-data" / "retail" / "online_retail_II.csv"
SOURCE_ROWS = 1_067_371                # rows in online_retail_II.csv from get_retail.py

ROWS_PER_FILE = 1_000_000              # one fact file per million rows
ROW_GROUP_SIZE = 262_144               # Parquet row groups of about a quarter of a million rows
LINES_PER_CUSTOMER = 40                # 10 million lines -> 250,000 customers

FACT_FOLDER = "fact_sales"
DIM_FILES = ("dim_date.parquet", "dim_product.parquet", "dim_customer.parquet")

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

FIRST_CALENDAR_DAY = "2009-01-01"      # dim_date covers whole years
LAST_CALENDAR_DAY = "2011-12-31"
SEED_PREFIX = "pbi-v3/salesboard-scale/v1/"

# Bank holidays in England and Wales, 2009 to 2011 (gov.uk). The shop was closed.
HOLIDAYS = [
    "2009-01-01", "2009-04-10", "2009-04-13", "2009-05-04", "2009-05-25", "2009-08-31",
    "2009-12-25", "2009-12-28",
    "2010-01-01", "2010-04-02", "2010-04-05", "2010-05-03", "2010-05-31", "2010-08-30",
    "2010-12-27", "2010-12-28",
    "2011-01-03", "2011-04-22", "2011-04-25", "2011-04-29", "2011-05-02", "2011-05-30",
    "2011-08-29", "2011-12-26", "2011-12-27",
]

# Product categories: Online Retail II has none, so a category is chosen from words in
# the product name. First match wins (a CHRISTMAS LIGHT is Christmas, not Lighting).
# The same rules as the kit's data/salesdesk lookups.
CATEGORIES = [
    ("Christmas", r"CHRISTMAS|XMAS|ADVENT|SANTA|REINDEER|NATIVITY|BAUBLE|TREE DECORATION"),
    ("Bags and purses", r"\bBAGS?\b|PURSE|SHOPPER|TOTE|WALLET|HOLDALL"),
    ("Lighting and candles", r"CANDLE|T-LIGHT|TEA ?LIGHT|LANTERN|\bLIGHTS?\b|\bLAMP|NIGHTLIGHT|\bLED\b"),
    ("Kitchen and dining", (r"\bMUGS?\b|\bCUPS?\b|SAUCER|PLATE|BOWL|TEAPOT|TEA TOWEL|CAKE|BAKING|\bJARS?\b|"
                           r"\bTINS?\b|NAPKIN|CUTLERY|KITCHEN|LUNCH BOX|BOTTLE|SPOON|\bTRAY|APRON|EGG|"
                           r"BEAKER|GLASS|JUG|COASTER|PLACEMAT|STRAWS|CHOPSTICK|CAKESTAND|DOILY|BREAD")),
    ("Paper and cards", (r"\bCARDS?\b|\bWRAP|PAPER|NOTEBOOK|NOTE BOOK|\bPENS?\b|PENCIL|STICKER|ENVELOPE|"
                        r"TISSUES?|RIBBON|GIFT TAG|CHALK|DIARY|JOURNAL|ERASER|RUBBER|STATIONERY|"
                        r"CALENDAR|BUNTING|CONFETTI|BOOK")),
    ("Toys and games", (r"\bTOYS?\b|\bGAMES?\b|\bDOLLS?\b|PUZZLE|JIGSAW|BLOCKS|SPACEBOY|SNAP|PLAYHOUSE|"
                       r"CHILDRENS|CHILDREN'S|CHILDS|FELTCRAFT|PAINT SET|ROCKING HORSE|DOMINO|SKIPPING|"
                       r"SPINNING|KIDS|TEDDY|BALLOON|CRAYON|COLOURING")),
    ("Bath and beauty", (r"SOAP|\bBATH|SPONGE|INCENSE|LIP GLOSS|NAIL|COSMETIC|MAKE UP|TOILETRY|WASH BAG|"
                        r"PERFUME|SCENTED|OIL BURNER|HAND WARMER")),
    ("Garden and outdoor", (r"GARDEN|\bPLANT|WATERING|BIRD ?HOUSE|BIRD FEEDER|FLOWER POT|PLANTER|PICNIC|"
                           r"\bPARASOL|UMBRELLA|HAMMOCK|SEED")),
    ("Jewellery and accessories", (r"NECKLACE|NECKL|BRACELET|EARRING|\bRING\b|HAIR|SCARF|CHARM|BROOCH|"
                                  r"KEY ?RING|JEWEL|DIAMANTE|BEAD|GLOVES|HAT\b|SLIPPER")),
    ("Home decor", (r"FRAME|CLOCK|CUSHION|\bSIGN\b|MIRROR|\bHOOKS?\b|DOORSTOP|DOOR STOP|VASE|WALL|DOOR|"
                   r"HANGING|DECORATION|HEART|\bBOX\b|BOXES|STORAGE|BASKET|DRAWER|CABINET|SHELF|"
                   r"THROW|BLANKET|QUILT|RUG|ORNAMENT|WREATH|GARLAND|CHIME|PHOTO|LOVE")),
]
OTHER_CATEGORY = "Gifts and other"

# Country (spelled as in Online Retail II) -> region. The same as the kit's countries.csv.
REGIONS = {
    "United Kingdom": "United Kingdom", "EIRE": "Europe", "Channel Islands": "Europe",
    "Germany": "Europe", "France": "Europe", "Netherlands": "Europe", "Spain": "Europe",
    "Switzerland": "Europe", "Belgium": "Europe", "Portugal": "Europe", "Italy": "Europe",
    "Sweden": "Europe", "Norway": "Europe", "Cyprus": "Europe", "Finland": "Europe",
    "Austria": "Europe", "Denmark": "Europe", "Greece": "Europe", "Poland": "Europe",
    "Malta": "Europe", "Iceland": "Europe", "Lithuania": "Europe", "Czech Republic": "Europe",
    "European Community": "Europe", "Australia": "Asia Pacific", "Japan": "Asia Pacific",
    "Hong Kong": "Asia Pacific", "Singapore": "Asia Pacific", "Korea": "Asia Pacific",
    "Thailand": "Asia Pacific", "United Arab Emirates": "Middle East", "Israel": "Middle East",
    "Bahrain": "Middle East", "Lebanon": "Middle East", "Saudi Arabia": "Middle East",
    "USA": "Americas", "Canada": "Americas", "Brazil": "Americas", "Bermuda": "Americas",
    "West Indies": "Americas", "RSA": "Africa", "Nigeria": "Africa", "Unspecified": "Unknown",
}

# Days from the invoice to the shipment, by the customer's region (unknown customers: 2).
SHIP_DAYS = {"United Kingdom": 2, "Europe": 4}
SHIP_DAYS_ELSEWHERE = 7

# Text for line_note: a warehouse note written on some invoice lines.
COURIERS = ["Royal Mail Tracked 48", "DPD next working day", "Parcelforce Express 24",
            "Hermes standard parcel", "UPS Express Saver", "DHL Parcel UK"]
REMARKS = [
    "Customer asked for the items to be wrapped separately in tissue paper.",
    "Leave with a neighbour or in the porch if nobody answers the door.",
    "Fragile: pack with extra bubble wrap and mark the box this way up.",
    "Part of a repeat order, check the stock count before the van leaves.",
    "Gift order, do not put the invoice or any prices inside the parcel.",
    "Shop customer, deliver to the back entrance before ten in the morning.",
    "Second attempt after the first parcel came back as damaged in transit.",
    "Large order, split into two boxes if the weight passes twenty kilograms.",
    "Customer will collect from the depot, keep the parcel on the shelf.",
    "Trade customer, put the purchase order number on the delivery note.",
    "Replacement for an item reported missing from an earlier delivery.",
    "No special handling needed.",
]
NOTE_SHARE = 0.45                      # share of lines that carry a note


# ---------------------------------------------------------------------------
# The student's own settings
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Settings:
    """Everything that differs from one student to the next."""

    seed: int              # used by hash() in the SQL
    price_factor: float    # all prices are this much higher or lower than Online Retail II's
    growth: float          # yearly growth in the number of lines (0.12 means +12% a year)
    unknown_share: float   # share of invoices with no customer (customer_key -1)
    cancel_share: float    # share of invoices that are cancellations
    focus_country: str     # one export country that sells more than in Online Retail II
    focus_boost: float     # how much more


def student_seed(student: str) -> int:
    """The same id gives the same number on every computer and Python version."""
    key = SEED_PREFIX + student.strip().lower()
    return int.from_bytes(hashlib.sha256(key.encode("utf-8")).digest()[:8], "big")


def make_settings(student: str) -> Settings:
    """Draw the student's settings. Only random() is used: it is stable across Python versions."""
    rng = random.Random(student_seed(student))

    def between(low: float, high: float) -> float:
        return round(low + rng.random() * (high - low), 4)

    exporters = ["Germany", "France", "EIRE", "Netherlands", "Spain", "Switzerland",
                 "Belgium", "Australia", "Sweden", "Portugal"]
    return Settings(
        seed=int(rng.random() * 2_000_000_000),
        price_factor=between(0.90, 1.15),
        growth=between(-0.05, 0.30),
        unknown_share=between(0.15, 0.25),
        cancel_share=between(0.10, 0.18),
        focus_country=exporters[int(rng.random() * len(exporters))],
        focus_boost=between(2.0, 4.0),
    )


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------

def sql_text(value: str) -> str:
    """A Python string as an SQL text literal: 'it''s'."""
    return "'" + value.replace("'", "''") + "'"


def sql_list(values: list[str]) -> str:
    """A Python list of strings as a DuckDB list literal: ['a', 'b']."""
    return "[" + ", ".join(sql_text(v) for v in values) + "]"


def path_text(path: Path) -> str:
    """A file path as an SQL text literal, with forward slashes (DuckDB accepts them on Windows)."""
    return sql_text(path.resolve().as_posix())


def peak_memory_bytes() -> int | None:
    """The most memory this program has used so far, or None if it cannot be measured."""
    try:
        if sys.platform == "win32":
            import ctypes
            from ctypes import wintypes

            class Counters(ctypes.Structure):
                _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                            ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                            ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                            ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                            ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                            ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]

            counters = Counters()
            counters.cb = ctypes.sizeof(Counters)
            kernel32 = ctypes.WinDLL("kernel32")
            kernel32.GetCurrentProcess.restype = wintypes.HANDLE
            kernel32.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
            process = kernel32.GetCurrentProcess()
            if kernel32.K32GetProcessMemoryInfo(process, ctypes.byref(counters), counters.cb):
                return int(counters.PeakWorkingSetSize)
            return None
        import resource
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return peak if sys.platform == "darwin" else peak * 1024
    except Exception:  # noqa: BLE001 - measuring memory must never stop the script
        return None


def megabytes(size: int) -> str:
    return f"{size / 1_000_000:,.1f} MB"


def connect(work_folder: Path) -> duckdb.DuckDBPyConnection:
    """An in-memory DuckDB with a memory cap and a private folder for spill files."""
    con = duckdb.connect()
    con.execute("SET memory_limit = '2GB'")
    con.execute(f"SET temp_directory = {path_text(work_folder)}")
    con.execute("SET preserve_insertion_order = true")
    return con


# ---------------------------------------------------------------------------
# Step 1: read Online Retail II and learn its shapes
# ---------------------------------------------------------------------------

def load_source(con: duckdb.DuckDBPyConnection, source: Path) -> None:
    """Read online_retail_II.csv into the table src, every value typed."""
    con.execute(f"""
        CREATE TABLE src AS
        SELECT "Invoice"                                      AS invoice,
               upper(trim("StockCode"))                       AS stock_code,
               trim(regexp_replace("Description", '\\s+', ' ', 'g')) AS description,
               TRY_CAST("Quantity" AS INTEGER)                AS quantity,
               TRY_CAST("InvoiceDate" AS TIMESTAMP)           AS invoice_time,
               TRY_CAST("Price" AS DOUBLE)                    AS price,
               "Customer ID"                                  AS customer_id,
               "Country"                                      AS country
        FROM read_csv({path_text(source)}, header = true, all_varchar = true)
    """)
    rows = con.execute("SELECT count(*) FROM src").fetchone()[0]
    if rows != SOURCE_ROWS:
        sys.exit(f"{source.as_posix()} has {rows:,} rows, not {SOURCE_ROWS:,}. "
                 "Download it again with get_retail.py (see README.md).")
    # Only real products: five digits and up to two letters (POST, DOT, M and the like are fees).
    con.execute("""
        CREATE TABLE src_lines AS
        SELECT * FROM src
        WHERE regexp_full_match(stock_code, '[0-9]{5}[A-Z]{0,2}') AND invoice_time IS NOT NULL
    """)


def category_sql(column: str) -> str:
    """The CATEGORIES rules as one SQL CASE expression."""
    whens = " ".join(f"WHEN regexp_matches({column}, {sql_text(pattern)}) THEN {sql_text(label)}"
                     for label, pattern in CATEGORIES)
    return f"CASE {whens} ELSE {sql_text(OTHER_CATEGORY)} END"


def build_products(con: duckdb.DuckDBPyConnection, s: Settings) -> None:
    """One row per product: name, category, typical price and quantities, and how often it sells."""
    con.execute(f"""
        CREATE TABLE products AS
        WITH sales AS (
            SELECT * FROM src_lines
            WHERE invoice NOT LIKE 'C%' AND invoice NOT LIKE 'A%'
              AND quantity BETWEEN 1 AND 5000 AND price > 0 AND description <> ''
        ),
        names AS (
            SELECT stock_code, upper(description) AS name, count(*) AS n FROM sales GROUP BY ALL
        ),
        best_name AS (
            SELECT stock_code, name FROM names
            QUALIFY row_number() OVER (PARTITION BY stock_code ORDER BY n DESC, name) = 1
        ),
        stats AS (
            SELECT stock_code,
                   count(*)                                         AS lines,
                   quantile_disc(price, 0.5)                        AS price,
                   quantile_disc(quantity, [0.1, 0.3, 0.5, 0.7, 0.9]) AS quantities
            FROM sales GROUP BY stock_code
        )
        SELECT row_number() OVER (ORDER BY st.stock_code)::INTEGER AS product_key,
               st.stock_code, b.name AS description, {category_sql('b.name')} AS category,
               -- the student's price: Online Retail II's typical price times price_factor, in pence
               greatest(1, round(st.price * {s.price_factor} * 100))::BIGINT AS price_pence,
               st.quantities, st.lines
        FROM stats st JOIN best_name b USING (stock_code)
        ORDER BY st.stock_code
    """)
    # How often each product sells: Online Retail II's line count, made a little higher or
    # lower per student, so each student has a different list of best sellers.
    con.execute("""
        CREATE TABLE product_pick AS
        WITH w AS (
            SELECT product_key, lines * (0.4 + 1.2 * rnd(product_key, 11)) AS weight FROM products
        )
        SELECT product_key,
               (sum(weight) OVER (ORDER BY product_key) - weight) / sum(weight) OVER () AS cum_lo
        FROM w ORDER BY cum_lo
    """)


def build_shapes(con: duckdb.DuckDBPyConnection, s: Settings) -> None:
    """Seasons, opening hours, invoice sizes and countries, all learnt from Online Retail II."""
    # Which days the shop traded and how busy each was, plus the student's growth trend.
    con.execute(f"""
        CREATE TABLE day_pick AS
        WITH d AS (
            SELECT CAST(invoice_time AS DATE) AS day, count(*) AS lines FROM src_lines GROUP BY 1
        ), w AS (
            SELECT day,
                   lines * greatest(0.2, 1 + {s.growth} * (day - DATE '2010-12-01') / 365.0)
                         * (0.85 + 0.3 * rnd(day - DATE '2000-01-01', 21)) AS weight
            FROM d
        )
        SELECT day, (sum(weight) OVER (ORDER BY day) - weight) / sum(weight) OVER () AS cum_lo
        FROM w ORDER BY cum_lo
    """)
    # The minute of the day at which invoices start.
    con.execute("""
        CREATE TABLE clock_pick AS
        WITH i AS (SELECT DISTINCT invoice, invoice_time FROM src_lines),
        m AS (SELECT hour(invoice_time) * 60 + minute(invoice_time) AS minute_of_day, count(*) AS n
              FROM i GROUP BY 1)
        SELECT minute_of_day, (sum(n) OVER (ORDER BY minute_of_day) - n) / sum(n) OVER () AS cum_lo
        FROM m ORDER BY cum_lo
    """)
    # How many lines an invoice has: one table for sales, one for cancellations.
    con.execute("""
        CREATE TABLE size_pick AS
        WITH i AS (SELECT invoice, invoice LIKE 'C%' AS is_cancel, count(*) AS n
                   FROM src_lines WHERE invoice NOT LIKE 'A%' GROUP BY ALL),
        s AS (SELECT is_cancel, least(n, 400) AS n, count(*) AS invoices FROM i GROUP BY ALL)
        SELECT is_cancel, n,
               (sum(invoices) OVER (PARTITION BY is_cancel ORDER BY n) - invoices)
                   / sum(invoices) OVER (PARTITION BY is_cancel) AS cum_lo
        FROM s ORDER BY is_cancel, cum_lo
    """)
    # Countries, weighted by the lines of known customers, with one export country boosted.
    regions = ", ".join(f"({sql_text(c)}, {sql_text(r)})" for c, r in REGIONS.items())
    con.execute(f"CREATE TABLE regions AS SELECT * FROM (VALUES {regions}) t(country, region)")
    con.execute(f"""
        CREATE TABLE country_pick AS
        WITH c AS (
            SELECT country, count(*) * CASE WHEN country = {sql_text(s.focus_country)}
                                            THEN {s.focus_boost} ELSE 1 END AS weight
            FROM src_lines WHERE customer_id IS NOT NULL AND customer_id <> '' GROUP BY country
        )
        SELECT c.country, coalesce(r.region, 'Unknown') AS region,
               (sum(weight) OVER (ORDER BY c.country) - weight) / sum(weight) OVER () AS cum_lo
        FROM c LEFT JOIN regions r USING (country) ORDER BY cum_lo
    """)


# ---------------------------------------------------------------------------
# Step 2: the dimensions
# ---------------------------------------------------------------------------

def build_dim_date(con: duckdb.DuckDBPyConnection) -> None:
    """One row per calendar day of 2009, 2010 and 2011. The fiscal year runs April to March."""
    con.execute(f"""
        CREATE TABLE dim_date AS
        SELECT (year(d) * 10000 + month(d) * 100 + day(d))::INTEGER AS date_key,
               d::DATE                                            AS full_date,
               year(d)::INTEGER                                   AS year,
               month(d)::INTEGER                                  AS month,
               monthname(d)                                       AS month_name,
               quarter(d)::INTEGER                                AS quarter,
               -- fiscal year 2011 runs from 1 April 2010 to 31 March 2011
               (year(d) + CASE WHEN month(d) >= 4 THEN 1 ELSE 0 END)::INTEGER AS fiscal_year,
               ((month(d) + 8) % 12 + 1)::INTEGER                  AS fiscal_month,
               d::DATE IN (SELECT unnest({sql_list(HOLIDAYS)})::DATE) AS is_holiday
        FROM range(DATE '{FIRST_CALENDAR_DAY}', DATE '{LAST_CALENDAR_DAY}' + 1, INTERVAL 1 DAY) t(d)
        ORDER BY date_key
    """)


def build_dim_product(con: duckdb.DuckDBPyConnection) -> None:
    con.execute("""
        CREATE TABLE dim_product AS
        SELECT product_key, stock_code, description, category FROM products ORDER BY product_key
    """)


def build_dim_customer(con: duckdb.DuckDBPyConnection, customers: int) -> None:
    """The customers, each in one country, plus the unknown member -1 for sales without a customer."""
    con.execute(f"""
        CREATE TABLE dim_customer AS
        WITH c AS (SELECT i::INTEGER AS customer_key, rnd(i, 31) AS u FROM range(1, {customers} + 1) t(i))
        SELECT -1 AS customer_key, -1 AS customer_id, 'Unknown' AS country, 'Unknown' AS region,
               DATE '2009-12-01' AS valid_from, DATE '9999-12-31' AS valid_to, true AS is_current
        UNION ALL
        SELECT c.customer_key, (100000 + c.customer_key)::INTEGER, k.country, k.region,
               DATE '2009-12-01', DATE '9999-12-31', true
        FROM c ASOF JOIN country_pick k ON c.u >= k.cum_lo
        ORDER BY customer_key
    """)


# ---------------------------------------------------------------------------
# Step 3: invoices, then the fact lines
# ---------------------------------------------------------------------------

def build_invoices(con: duckdb.DuckDBPyConnection, s: Settings, rows: int, customers: int) -> int:
    """One row per invoice: number, date, time, customer and how many lines it has.

    Invoices are numbered in date order. Their lines are numbered one after another
    across the whole data (first_row), so the total is exactly `rows` lines.
    """
    candidates = rows // 4 + 1000        # far more than needed; the extra ones are dropped
    con.execute(f"""
        CREATE TABLE invoices AS
        WITH c AS (
            SELECT i, rnd(i, 1) < {s.cancel_share} AS is_cancel, rnd(i, 2) AS u_size
            FROM range({candidates}) t(i)
        ),
        sized AS (
            SELECT c.i, c.is_cancel, z.n FROM c ASOF JOIN size_pick z
            ON c.is_cancel = z.is_cancel AND c.u_size >= z.cum_lo
        ),
        placed AS (
            SELECT *, sum(n) OVER (ORDER BY i ROWS UNBOUNDED PRECEDING) - n AS first_row FROM sized
        ),
        kept AS (
            SELECT i, is_cancel, first_row, least(n, {rows} - first_row) AS n_lines,
                   -- where this invoice falls in the data decides its day (busy days get more)
                   (first_row + 0.5) / {rows} AS position, rnd(i, 3) AS u_clock
            FROM placed WHERE first_row < {rows}
        ),
        dated AS (
            SELECT k.*, d.day FROM kept k ASOF JOIN day_pick d ON k.position >= d.cum_lo
        ),
        timed AS (
            SELECT t.*, m.minute_of_day FROM dated t ASOF JOIN clock_pick m ON t.u_clock >= m.cum_lo
        )
        SELECT i AS invoice_index,
               CASE WHEN is_cancel THEN 'C' ELSE '' END || (2000001 + i)::VARCHAR AS invoice_no,
               is_cancel, first_row::BIGINT AS first_row, n_lines::BIGINT AS n_lines,
               day + to_seconds(minute_of_day * 60 + floor(rnd(i, 4) * 60)::INTEGER) AS invoice_time,
               (year(day) * 10000 + month(day) * 100 + day(day))::INTEGER AS date_key,
               CASE WHEN rnd(i, 5) < {s.unknown_share} THEN -1
                    -- a few customers buy far more often than the rest
                    ELSE 1 + least({customers} - 1, floor({customers} * pow(rnd(i, 6), 1.6)))::INTEGER
               END AS customer_key
        FROM timed ORDER BY i
    """)
    return con.execute("SELECT count(*) FROM invoices").fetchone()[0]


def fact_select(s: Settings, rows: int, low: int, high: int) -> str:
    """The SQL that makes fact lines number `low` to `high - 1`, in order."""
    ship_case = " ".join(f"WHEN {sql_text(r)} THEN {d}" for r, d in SHIP_DAYS.items())
    return f"""
        WITH lines AS (
            SELECT v.*, unnest(range(v.n_lines)) AS line_index
            FROM invoices v
            WHERE v.first_row < {high} AND v.first_row + v.n_lines > {low}
        ),
        numbered AS (
            -- every line of these invoices, also those outside this part: the wobble below
            -- needs the whole invoice; the lines of this part are kept at the end
            SELECT *, first_row + line_index AS row_id, rnd(first_row + line_index, 7) AS u_product
            FROM lines
        ),
        picked AS (
            SELECT n.*, p.product_key FROM numbered n ASOF JOIN product_pick p ON n.u_product >= p.cum_lo
        ),
        priced AS (
            SELECT k.*, p.stock_code, p.description, p.category, p.price_pence,
                   p.quantities[1 + floor(rnd(k.row_id, 8) * 5)::INTEGER]
                       * CASE WHEN k.is_cancel THEN -1 ELSE 1 END AS quantity,
                   c.country, c.region,
                   -- a small wobble that adds up to exactly zero inside each invoice and category:
                   -- the lines of one invoice and one category, in row order, each add
                   -- wobble(this line) and take away wobble(next line); the first adds nothing
                   -- and the last takes nothing away. So any total over whole invoices (a day,
                   -- a customer, a country) or over a category is the same after rounding.
                   CASE WHEN row_number() OVER grp = 1 THEN 0
                        ELSE floor(rnd(k.row_id, 10) * 4999)::INTEGER - 2499 END AS wobble_here,
                   CASE WHEN lead(k.row_id) OVER grp IS NULL THEN 0
                        ELSE floor(rnd(lead(k.row_id) OVER grp, 10) * 4999)::INTEGER - 2499 END AS wobble_next
            FROM picked k
            JOIN products p USING (product_key)
            JOIN dim_customer c USING (customer_key)
            WINDOW grp AS (PARTITION BY k.invoice_index, p.category ORDER BY k.row_id)
        )
        SELECT invoice_no,
               (line_index + 1)::INTEGER AS line_no,
               -- a unique id for every line, in the usual 8-4-4-4-12 layout
               regexp_replace(md5('{s.seed}:' || row_id::VARCHAR),
                              '^(.{{8}})(.{{4}})(.{{4}})(.{{4}})(.{{12}})$', '\\1-\\2-\\3-\\4-\\5') AS line_guid,
               -- the moment the line was scanned: the invoice time plus a few seconds per line
               invoice_time + to_seconds(least(line_index * 7 + floor(rnd(row_id, 12) * 7), 10799)::INTEGER)
                   AS sold_at,
               date_key,
               (year(d.ship) * 10000 + month(d.ship) * 100 + day(d.ship))::INTEGER AS ship_date_key,
               product_key, customer_key, stock_code, description, category, country, region,
               quantity::INTEGER AS quantity,
               round(price_pence / 100.0 + (floor(rnd(row_id, 9) * 9999) - 4999) / 1000000.0, 6) AS unit_price,
               round(quantity * price_pence / 100.0 + (wobble_here - wobble_next) / 1000000.0, 6) AS amount,
               is_cancel AS is_cancellation,
               CASE WHEN rnd(row_id, 13) < {NOTE_SHARE} THEN
                   'Picked at bay ' || (1 + floor(rnd(row_id, 14) * 40))::INTEGER::VARCHAR
                   || ', packed by team ' || (1 + floor(rnd(row_id, 15) * 25))::INTEGER::VARCHAR
                   || ', sent with ' || {sql_list(COURIERS)}[1 + floor(rnd(row_id, 16) * {len(COURIERS)})::INTEGER]
                   || '. ' || {sql_list(REMARKS)}[1 + floor(rnd(row_id, 17) * {len(REMARKS)})::INTEGER]
               END AS line_note
        FROM priced,
             LATERAL (SELECT CAST(invoice_time AS DATE)
                             + CASE region {ship_case} WHEN 'Unknown' THEN 2 ELSE {SHIP_DAYS_ELSEWHERE} END
                             AS ship) d
        WHERE row_id >= {low} AND row_id < {high}
        ORDER BY row_id
    """


# ---------------------------------------------------------------------------
# Writing, checking and the command line
# ---------------------------------------------------------------------------

def parquet_options() -> str:
    return f"(FORMAT parquet, COMPRESSION snappy, ROW_GROUP_SIZE {ROW_GROUP_SIZE})"


def remove_old_parts(fact_dir: Path) -> None:
    """Delete fact files from an earlier run (only our own part-*.parquet files)."""
    for old in fact_dir.glob("part-*.parquet"):
        old.unlink()


def generate(student: str, rows: int, out: Path, source: Path) -> list[tuple[Path, int]]:
    """Make every file. Returns (path, rows) for each file written."""
    s = make_settings(student)
    customers = max(1000, rows // LINES_PER_CUSTOMER)
    out.mkdir(parents=True, exist_ok=True)
    fact_dir = out / FACT_FOLDER
    fact_dir.mkdir(exist_ok=True)
    remove_old_parts(fact_dir)

    work = Path(tempfile.mkdtemp(prefix="make_scale_"))
    written: list[tuple[Path, int]] = []
    try:
        con = connect(work)
        # rnd(a, b): a number from 0 up to 1, always the same for the same a, b and student.
        con.execute(f"CREATE MACRO rnd(a, b) AS (hash(a, b, {s.seed}) % 1000000007)::DOUBLE / 1000000007")
        load_source(con, source)
        build_products(con, s)
        build_shapes(con, s)
        build_dim_date(con)
        build_dim_product(con)
        build_dim_customer(con, customers)
        build_invoices(con, s, rows, customers)

        for name in DIM_FILES:
            path = out / name
            table = name.removesuffix(".parquet")
            con.execute(f"COPY (SELECT * FROM {table}) TO {path_text(path)} {parquet_options()}")
            written.append((path, con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]))

        parts = math.ceil(rows / ROWS_PER_FILE)
        for part in range(parts):
            low, high = part * ROWS_PER_FILE, min(rows, (part + 1) * ROWS_PER_FILE)
            path = fact_dir / f"part-{part:03d}.parquet"
            con.execute(f"COPY ({fact_select(s, rows, low, high)}) TO {path_text(path)} {parquet_options()}")
            written.append((path, high - low))
            print(f"  fact part {part + 1} of {parts} written", flush=True)
        con.close()
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return written


def check(out: Path, rows: int) -> str:
    """Re-read the files and check them. Returns 'OK ...' or the first problem found."""
    fact_dir = out / FACT_FOLDER
    missing = [n for n in DIM_FILES if not (out / n).exists()]
    parts = sorted(fact_dir.glob("part-*.parquet")) if fact_dir.exists() else []
    if missing or not parts:
        return f"Problem: missing files in {out.as_posix()}: {missing or [FACT_FOLDER + '/part-*.parquet']}"

    work = Path(tempfile.mkdtemp(prefix="make_scale_check_"))
    try:
        con = connect(work)
        fact = f"read_parquet({path_text(fact_dir)} || '/part-*.parquet')"
        for name in DIM_FILES:
            con.execute(f"CREATE VIEW {name.removesuffix('.parquet')} AS SELECT * FROM read_parquet({path_text(out / name)})")
        con.execute(f"CREATE VIEW fact_sales AS SELECT * FROM {fact}")

        for table, columns in [("fact_sales", FACT_COLUMNS), *DIM_COLUMNS.items()]:
            found = [r[0] for r in con.execute(f"DESCRIBE {table}").fetchall()]
            if found != columns:
                return f"Problem: {table} has columns {found}, expected {columns}"

        found_rows = con.execute("SELECT count(*) FROM fact_sales").fetchone()[0]
        if found_rows != rows:
            return f"Problem: fact_sales has {found_rows:,} rows, expected {rows:,} (did you use the same --rows or --profile?)"

        for table, key in [("dim_date", "date_key"), ("dim_product", "product_key"), ("dim_customer", "customer_key")]:
            n, distinct = con.execute(f"SELECT count(*), count(DISTINCT {key}) FROM {table}").fetchone()
            if n != distinct:
                return f"Problem: {table}.{key} is not unique ({n - distinct:,} repeats)"

        tests = [
            ("product_key not in dim_product",
             "SELECT count(*) FROM fact_sales f ANTI JOIN dim_product p USING (product_key)"),
            ("customer_key not in dim_customer",
             "SELECT count(*) FROM fact_sales f ANTI JOIN dim_customer c USING (customer_key)"),
            ("date_key not in dim_date",
             "SELECT count(*) FROM fact_sales f ANTI JOIN dim_date d USING (date_key)"),
            ("ship_date_key not in dim_date",
             "SELECT count(*) FROM fact_sales f ANTI JOIN dim_date d ON f.ship_date_key = d.date_key"),
            ("sold_at on a different day from date_key",
             "SELECT count(*) FROM fact_sales WHERE strftime(sold_at, '%Y%m%d')::INTEGER <> date_key"),
            ("invoice lines not numbered 1, 2, 3 ...",
             ("SELECT count(*) FROM (SELECT invoice_no FROM fact_sales GROUP BY invoice_no "
             "HAVING count(*) <> max(line_no) OR count(DISTINCT line_no) <> count(*))")),
            ("amounts that do not match the rounded line value",
             "SELECT count(*) FROM fact_sales WHERE abs(amount - round(amount, 2)) >= 0.005"),
        ]
        for label, query in tests:
            bad = con.execute(query).fetchone()[0]
            if bad:
                return f"Problem: {bad:,} rows with {label}"

        invoices, quantity, amount, rounded = con.execute(
            "SELECT count(DISTINCT invoice_no), sum(quantity), sum(amount), sum(round(amount, 2)) FROM fact_sales"
        ).fetchone()
        if round(amount, 2) != round(rounded, 2):
            return f"Problem: total amount {amount:.2f} differs from the line total {rounded:.2f}"
        # Rounding amount to 2 decimals must keep every year, country and category total.
        groups = con.execute(
            "SELECT count(*) FROM (SELECT date_key // 10000 AS y, country, category, sum(amount) AS a, "
            "sum(round(amount, 2)) AS r FROM fact_sales GROUP BY ALL) WHERE round(a, 2) <> round(r, 2)"
        ).fetchone()[0]
        if groups:
            return f"Problem: {groups:,} year, country and category totals change when amount is rounded"
        con.close()
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return (f"OK: {found_rows:,} lines in {len(parts)} files, {invoices:,} invoices, "
            f"total quantity {quantity:,}, total amount {amount:,.2f}")


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Make SalesBoard at scale (P13): the SalesBoard star as Parquet files, "
                    "10 million sales lines by default.",
        epilog="Example: uv run ~/pbi-kit/data/salesboard-scale/make_scale.py --student asha01 --profile 8gb",
    )
    parser.add_argument("--student", required=True,
                        help="your GitHub username in lower case; the same id always gives the same files")
    parser.add_argument("--rows", type=int, default=None,
                        help=f"how many sales lines to make (default {DEFAULT_ROWS:,})")
    parser.add_argument("--profile", choices=sorted(PROFILES),
                        help="'8gb' makes 2,000,000 lines, for a laptop with 8 GB of memory")
    parser.add_argument("--out", default=str(DEFAULT_OUT),
                        help="folder to write into (default ~/pbi-data/salesboard-scale); created if missing")
    parser.add_argument("--source", default=str(DEFAULT_SOURCE),
                        help="your online_retail_II.csv from P2 (default ~/pbi-data/retail/online_retail_II.csv)")
    parser.add_argument("--check", action="store_true",
                        help="do not make anything: re-read the files in --out and check row counts, keys "
                             "and totals (give the same --rows or --profile you made them with)")
    args = parser.parse_args(argv)
    if not args.student.strip():
        parser.error("--student must not be empty. Use your GitHub username.")
    if args.profile and args.rows is not None and args.rows != PROFILES[args.profile]:
        parser.error("give --rows or --profile, not both")
    args.rows = PROFILES[args.profile] if args.profile else (args.rows or DEFAULT_ROWS)
    if args.rows < 1000:
        parser.error("--rows must be at least 1000")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    out = Path(args.out).expanduser()
    if args.check:
        result = check(out, args.rows)
        print(result)
        return 0 if result.startswith("OK") else 1

    source = Path(args.source).expanduser()
    if not source.exists():
        sys.exit(f"Cannot find {source.as_posix()}.\n"
                 "Make it first (about 3 minutes, as in P2):\n"
                 "    uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail\n"
                 "or give the path of your copy with --source.")

    started = time.perf_counter()
    print(f"Making {args.rows:,} sales lines for {args.student.strip().lower()} in {out.as_posix()}")
    written = generate(args.student, args.rows, out, source)
    made = time.perf_counter() - started
    total = 0
    for path, n in written:
        size = path.stat().st_size
        total += size
        print(f"Wrote {path.relative_to(out).as_posix()}: {n:,} rows, {megabytes(size)}")
    print(f"Total {megabytes(total)} in {made:.0f} seconds")

    result = check(out, args.rows)
    print(result)
    peak = peak_memory_bytes()
    seconds = time.perf_counter() - started
    memory = f", peak memory {peak / 1_000_000_000:.2f} GB" if peak else ""
    print(f"Finished in {seconds:.0f} seconds{memory}")
    return 0 if result.startswith("OK") else 1


if __name__ == "__main__":
    sys.exit(main())
