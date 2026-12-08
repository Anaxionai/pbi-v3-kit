#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Make the ShopQuery web events: two years of browsing on the Online Retail II shop.

This is the web-event data for ShopQuery (P2). Online Retail II tells you what the
shop's customers ordered. This file tells you what people did on the shop's website:
which products they looked at, what they put in the cart and how far they got
through the checkout. Each student makes their own file from their student id, so
your numbers are not the same as anyone else's.

Run it in Git Bash (about half a minute):

    uv run ~/pbi-kit/data/shop/make_events.py --student <your-id>

<your-id> is your GitHub username in lower case. The same id always gives exactly
the same file, on any computer. The script needs the orders file first
(~/pbi-data/retail/online_retail_II.csv, from get_retail.py), because the web
customers are the shop's real customers and the web purchases line up with real
orders. It uses only the Python standard library, so there is nothing to install.

It writes ~/pbi-data/shopquery/web_events.csv: UTF-8, comma separated, one header
line, nine columns, one row per event. README.md in this folder explains every
column. The events are synthetic (made up by this script), so they are not personal
data; the customer ids are the anonymous numbers Online Retail II already uses.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import heapq
import random
import re
import sys
import time
from bisect import bisect_right
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date
from pathlib import Path

# ---------------------------------------------------------------------------
# The contract: file name, columns and the values some columns can hold
# ---------------------------------------------------------------------------

OUT_NAME = "web_events.csv"
HEADER = ["event_id", "session_id", "customer_id", "event_time", "event_name",
          "stock_code", "device", "country", "traffic_source"]
# The five steps of the checkout funnel, in order.
STEPS = ("view_item", "add_to_cart", "begin_checkout", "add_payment_info", "purchase")
# These steps are about the whole cart, not one product, so their stock_code is empty.
CART_STEPS = ("begin_checkout", "add_payment_info", "purchase")
DEVICES = ("desktop", "mobile", "tablet")
SOURCES = ("direct", "organic", "paid_search", "email", "social", "referral")

DEFAULT_OUT = Path.home() / "pbi-data" / "shopquery"
DEFAULT_RETAIL = Path.home() / "pbi-data" / "retail" / "online_retail_II.csv"
DEFAULT_ROWS = 1_400_000      # about 120 MB as CSV
SAMPLE_ROWS = 200

# The same dates as Online Retail II (1 Dec 2009 to 9 Dec 2011).
FIRST_DAY = date(2009, 12, 1)
LAST_DAY = date(2011, 12, 9)
EPOCH = date(1970, 1, 1).toordinal()
DAY = 86_400

# Sessions follow the usual web-analytics rule: a session ends after 30 minutes
# without an event. Inside a session no pause is longer than 28 minutes, and two
# sessions of the same customer are always more than 32 minutes apart, so the rule
# gives the same sessions whether you write "> 30 minutes" or ">= 30 minutes".
SESSION_TIMEOUT = 30 * 60
LONGEST_PAUSE = 28 * 60
SESSION_SPACING = 32 * 60
LONGEST_SESSION = 75 * 60     # no session lasts longer than this
BUSY_UNTIL = 70 * 60          # after this, the remaining events come quickly

# How many things people do in a session. Each pair is (chance of one more, most extra):
MORE_VIEWS_ONLY = (0.55, 11)  # extra product views in a session that only looks
MORE_IN_CART = (0.4, 5)       # extra products put in the cart (without a purchase)
MORE_BOUGHT = (0.55, 6)       # extra products in a purchase (beyond two)
MORE_LOOKS = (0.6, 5)         # extra product views in a session that adds to the cart

# How busy the website is in each hour of the day (UTC, 0 to 23). People browse
# in the evening too, so some sessions start before midnight and end after it.
HOUR_WEIGHTS = (2, 1, 1, 1, 1, 2, 3, 5, 7, 9, 10, 10, 10, 9, 9, 8, 8, 8, 9, 10, 10, 9, 7, 4)

SEED_PREFIX = "pbi-v3/shop-events/v1"
PRODUCT_CODE = re.compile(r"\d{5}[A-Za-z]*")  # real products; POST, DOT, M, BANK CHARGES are not
TIME_TEXT = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}")


# ---------------------------------------------------------------------------
# Random numbers that stay the same on every Python version
# ---------------------------------------------------------------------------

class Dice:
    """A small wrapper around random.Random, seeded from text.

    Python promises that random() gives the same numbers for the same seed on
    every version, but helpers such as randint() and choice() have changed in
    the past. So every helper here is built on random() alone.
    """

    def __init__(self, seed_text: str) -> None:
        # hash() changes every time Python starts, so we use SHA-256 instead.
        digest = hashlib.sha256(seed_text.encode("utf-8")).digest()
        self.rng = random.Random(int.from_bytes(digest[:8], "big"))

    def number(self, low: int, high: int) -> int:
        """A whole number from low to high, both included."""
        return low + int(self.rng.random() * (high - low + 1))

    def between(self, low: float, high: float) -> float:
        """A decimal number between low and high, rounded to 4 places."""
        return round(low + self.rng.random() * (high - low), 4)

    def chance(self, probability: float) -> bool:
        """True with the given probability, for example 0.25 for one in four."""
        return self.rng.random() < probability

    def pick(self, items):
        """One item from a list or a tuple."""
        return items[int(self.rng.random() * len(items))]

    def weighted(self, items, cumulative):
        """One item, chosen with the weights behind the running totals in cumulative."""
        return items[bisect_right(cumulative, self.rng.random() * cumulative[-1])]

    def more(self, probability: float, cap: int) -> int:
        """How many extra things happen: each one happens with the probability, up to cap."""
        count = 0
        while count < cap and self.rng.random() < probability:
            count += 1
        return count

    def shuffle(self, items: list) -> None:
        """Shuffle a list in place (the Fisher-Yates method)."""
        for i in range(len(items) - 1, 0, -1):
            j = int(self.rng.random() * (i + 1))
            items[i], items[j] = items[j], items[i]


def running_totals(weights) -> list[float]:
    """Running totals of a list of weights, for Dice.weighted."""
    totals, total = [], 0.0
    for weight in weights:
        total += weight
        totals.append(total)
    return totals


# ---------------------------------------------------------------------------
# Times: the shop's orders are in UK time, the web events in UTC
# ---------------------------------------------------------------------------

def last_sunday(year: int, month: int) -> int:
    """The day number (date.toordinal) of the last Sunday of March or October."""
    end = date(year, month, 31)
    return end.toordinal() - (end.weekday() + 1) % 7


def uk_summer_time(day: int) -> bool:
    """True when the UK clocks were one hour ahead of UTC (British Summer Time) that day.

    The orders are placed in the daytime, long after the 1 am switch, so the day is enough.
    """
    year = date.fromordinal(day).year
    return last_sunday(year, 3) <= day < last_sunday(year, 10)


_DAY_TEXT: dict[int, str] = {}


def time_text(seconds: int) -> str:
    """Seconds since 1 Jan 1970 (UTC) as ISO 8601 text, for example 2010-03-04T10:22:31."""
    day, rest = divmod(seconds, DAY)
    text = _DAY_TEXT.get(day)
    if text is None:
        text = _DAY_TEXT[day] = date.fromordinal(day + EPOCH).isoformat()
    hour, rest = divmod(rest, 3600)
    minute, second = divmod(rest, 60)
    return f"{text}T{hour:02d}:{minute:02d}:{second:02d}"


def day_start(day: int) -> int:
    """Seconds since 1 Jan 1970 at 00:00 UTC on a day number."""
    return (day - EPOCH) * DAY


# ---------------------------------------------------------------------------
# Reading Online Retail II
# ---------------------------------------------------------------------------

@dataclass
class Customer:
    customer_id: str
    country: str        # the country on most of their orders
    first_day: int      # day number of their first order
    last_day: int       # day number of their last order
    order_days: int     # on how many days they ordered


@dataclass
class Retail:
    rows: int
    customer_ids: set[str]                              # every customer id in the file
    customers: list[Customer]                           # sorted by customer id
    customer_days: list[tuple[str, int, int, str, tuple[str, ...]]]
    # one entry per customer and day with an order:
    # (customer id, day number, first order time in UTC seconds, country, products ordered)
    guest_orders: list[tuple[int, str, tuple[str, ...]]]
    # orders with no customer id: (order time in UTC seconds, country, products ordered)
    products: list[str]                                 # product stock codes
    product_totals: list[float]                         # running totals: popular products are seen more
    day_totals: list[float]                             # running totals of web traffic per day
    countries: list[str]
    country_totals: list[float]


def customer_text(value: str) -> str:
    """A customer id as plain digits: 13085.0 becomes 13085, a missing id becomes ''."""
    return value.strip().removesuffix(".0")


def read_retail(path: Path) -> Retail:
    """Read the orders file that get_retail.py wrote and keep what the web events need."""
    raw: dict[str, list] = {}            # invoice -> [first InvoiceDate text, customer, country, products]
    raw_customers: set[str] = set()
    product_lines: dict[str, int] = {}
    is_product: dict[str, bool] = {}
    rows = 0
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        header = next(reader, [])
        needed = ["Invoice", "StockCode", "Quantity", "InvoiceDate", "Price", "Customer ID", "Country"]
        missing = [name for name in needed if name not in header]
        if missing:
            raise SystemExit(f"{path} does not look like Online Retail II from get_retail.py: "
                             f"the columns {missing} are missing.")
        i_inv, i_code, i_qty, i_date, i_price, i_cust, i_country = (header.index(n) for n in needed)
        last_customer = None
        for row in reader:
            rows += 1
            customer = row[i_cust]
            if customer != last_customer:
                raw_customers.add(customer)
                last_customer = customer
            invoice, code, quantity, price = row[i_inv], row[i_code], row[i_qty], row[i_price]
            # Cancellations (C...) and bad-debt adjustments (A...) are not web purchases,
            # and neither are lines with no quantity or no price.
            if invoice[:1] in ("C", "A") or quantity[:1] in ("-", "0", "") or price[:1] in ("-", ""):
                continue
            if price.strip("0.") == "":
                continue
            good = is_product.get(code)
            if good is None:
                good = is_product[code] = PRODUCT_CODE.fullmatch(code) is not None
            if not good:
                continue
            product_lines[code] = product_lines.get(code, 0) + 1
            entry = raw.get(invoice)
            if entry is None:
                raw[invoice] = [row[i_date], customer, row[i_country], {code}]
            else:
                entry[0] = min(entry[0], row[i_date])
                entry[3].add(code)
    if not raw:
        raise SystemExit(f"{path} has no orders this script can use.")
    every_customer = {customer_text(c) for c in raw_customers} - {""}

    # The order times are UK time; the web events are in UTC.
    invoices = []
    for stamp, customer, country, codes in raw.values():
        try:
            day = date.fromisoformat(stamp[:10]).toordinal()
            local = day_start(day) + int(stamp[11:13]) * 3600 + int(stamp[14:16]) * 60
        except ValueError:
            raise SystemExit(f"{path} has an InvoiceDate this script cannot read: {stamp!r}. "
                             "Download the file again with get_retail.py.") from None
        utc = local - 3600 if uk_summer_time(day) else local
        invoices.append((utc, customer_text(customer), country, codes))

    # One entry per customer and day: a web purchase stands for that day's orders.
    days: dict[tuple[str, int], list] = {}
    guests = []
    orders_per_day: dict[int, int] = {}
    country_orders: dict[str, dict[str, int]] = {}
    for utc, customer, country, codes in invoices:
        day = utc // DAY + EPOCH
        orders_per_day[day] = orders_per_day.get(day, 0) + 1
        if not customer:
            guests.append((utc, country, tuple(sorted(codes))))
            continue
        per_country = country_orders.setdefault(customer, {})
        per_country[country] = per_country.get(country, 0) + 1
        entry = days.get((customer, day))
        if entry is None:
            days[(customer, day)] = [utc, country, set(codes)]
        else:
            if utc < entry[0]:
                entry[0], entry[1] = utc, country
            entry[2].update(codes)

    customer_days = sorted((c, d, e[0], e[1], tuple(sorted(e[2]))) for (c, d), e in days.items())
    customers: dict[str, Customer] = {}
    for c, d, _, _, _ in customer_days:
        known = customers.get(c)
        if known is None:
            counts = country_orders[c]
            main = min(counts, key=lambda name: (-counts[name], name))
            customers[c] = Customer(c, main, d, d, 1)
        else:
            known.last_day = d
            known.order_days += 1
    customer_list = [customers[c] for c in sorted(customers)]

    products = sorted(product_lines)
    # Every day of the two years gets web traffic: more on days with many orders.
    first, last = FIRST_DAY.toordinal(), LAST_DAY.toordinal()
    average = sum(orders_per_day.values()) / max(1, len(orders_per_day))
    day_weights = [orders_per_day.get(d, 0) + 0.6 * average + 1 for d in range(first, last + 1)]
    country_customers: dict[str, int] = {}
    for customer in customer_list:
        country_customers[customer.country] = country_customers.get(customer.country, 0) + 1
    countries = sorted(country_customers)
    return Retail(
        rows=rows,
        customer_ids=every_customer,
        customers=customer_list,
        customer_days=customer_days,
        guest_orders=sorted(guests),
        products=products,
        product_totals=running_totals(product_lines[p] for p in products),
        day_totals=running_totals(day_weights),
        countries=countries,
        country_totals=running_totals(country_customers[c] for c in countries),
    )


# ---------------------------------------------------------------------------
# The student's settings: what makes your shop different from everyone else's
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Settings:
    step_rates: tuple[float, float, float, float]
    # step_rates[k]: the share of sessions that reach STEPS[k] and go on to STEPS[k + 1]
    logged_in_share: float          # share of sessions without a purchase that are logged in
    device_weights: tuple[float, ...]
    source_weights: tuple[float, ...]
    duplicate_rate: float           # share of events the tracking system sent twice
    unknown_accounts: int           # customer ids on the website that the orders file lacks
    event_id_start: int
    session_id_start: int


def student_settings(student: str) -> Settings:
    """The settings for one student, from the student id alone."""
    dice = Dice(f"{SEED_PREFIX}|{student}|settings")
    # Each student's shop loses the most shoppers at a different step of the funnel.
    # Your funnel query finds that step; nothing else in the data tells you.
    weakest = dice.number(0, 3)
    while True:
        overall = dice.between(0.050, 0.070)      # sessions that end in a purchase
        weak_rate = dice.between(0.22, 0.32)
        shape = [0.46, 0.24, 0.17, 0.13]          # earlier steps usually lose more people
        others = [k for k in range(4) if k != weakest]
        weights = {k: shape[k] * dice.between(0.8, 1.2) for k in others}
        total = sum(weights.values())
        remaining = overall / weak_rate
        rates = [0.0] * 4
        rates[weakest] = weak_rate
        for k in others:
            rates[k] = round(remaining ** (weights[k] / total), 4)
        if min(rates[k] for k in others) >= weak_rate + 0.10 and max(rates) <= 0.93:
            break
    desktop, tablet = dice.between(0.42, 0.58), dice.between(0.06, 0.12)
    sources = (0.30, 0.28, 0.16, 0.10, 0.10, 0.06)
    return Settings(
        step_rates=tuple(rates),
        logged_in_share=dice.between(0.28, 0.40),
        device_weights=(desktop, round(1 - desktop - tablet, 4), tablet),
        source_weights=tuple(dice.between(0.7 * s, 1.3 * s) for s in sources),
        duplicate_rate=dice.between(0.0016, 0.0024),
        unknown_accounts=dice.number(200, 400),
        event_id_start=dice.number(10_000_000, 19_000_000),
        session_id_start=dice.number(1_000_000, 4_000_000),
    )


# ---------------------------------------------------------------------------
# Planning the sessions: who visits, when, and how far they get
# ---------------------------------------------------------------------------

@dataclass(slots=True)
class Session:
    start: int            # UTC seconds of the first event
    stage: int            # how many funnel steps the session reaches: 1 (view only) to 5 (purchase)
    customer: str         # customer id, or '' for a visitor who is not logged in
    country: str
    device: str
    source: str
    seed: int             # seeds this session's own random numbers
    purchase_at: int = 0  # UTC seconds of the purchase (stage 5 only)
    items: tuple[str, ...] = ()   # what goes in the cart (stage 5 only)


class Calendar:
    """Remembers when each customer is on the website, so their sessions never overlap."""

    def __init__(self) -> None:
        self.by_day: dict[tuple[str, int], list[tuple[int, int]]] = {}
        self.by_customer: dict[str, list[tuple[int, int]]] = {}

    def free(self, customer: str, start: int, end: int) -> bool:
        """True when the customer has no other session within 32 minutes of start..end."""
        for day in range(start // DAY - 1, end // DAY + 2):
            for other_start, other_end in self.by_day.get((customer, day), ()):
                if start < other_end + SESSION_SPACING and end + SESSION_SPACING > other_start:
                    return False
        return True

    def add(self, customer: str, start: int, end: int) -> None:
        for day in {start // DAY, end // DAY}:
            self.by_day.setdefault((customer, day), []).append((start, end))
        self.by_customer.setdefault(customer, []).append((start, end))


def rows_per_session(rates) -> float:
    """About how many events an average session has, for these step rates."""

    def mean(more: tuple[float, int]) -> float:
        probability, cap = more
        return sum(probability ** k for k in range(1, cap + 1))

    per_stage = [1 + mean(MORE_VIEWS_ONLY)]
    cart = 2 * (1 + mean(MORE_IN_CART)) + mean(MORE_LOOKS)
    per_stage += [cart, cart + 1, cart + 2, 2 * (2 + mean(MORE_BOUGHT)) + mean(MORE_LOOKS) + 3]
    reach = [1.0]
    for rate in rates:
        reach.append(reach[-1] * rate)
    stop_here = [reach[k] - reach[k + 1] for k in range(4)] + [reach[4]]
    return sum(share * rows for share, rows in zip(stop_here, per_stage))


def session_seed(base: int, number: int) -> int:
    return base * 10_000_019 + number


def plan_sessions(student: str, retail: Retail, settings: Settings,
                  target_rows: int) -> list[Session]:
    """Every session of the two years, sorted by start time."""
    dice = Dice(f"{SEED_PREFIX}|{student}|plan")
    seed_base = dice.number(1, 2**31)
    hours = list(range(24))
    hour_totals = running_totals(HOUR_WEIGHTS)
    device_totals = running_totals(settings.device_weights)
    source_totals = running_totals(settings.source_weights)
    # Logged-in customers open the shop's emails more often than anonymous visitors.
    member_sources = running_totals(w * (2.5 if s == "email" else 1.0)
                                    for s, w in zip(SOURCES, settings.source_weights))
    first_day, last_day = FIRST_DAY.toordinal(), LAST_DAY.toordinal()
    calendar = Calendar()
    sessions: list[Session] = []

    def new_session(stage, customer, country, start=0, purchase_at=0, items=()):
        totals = member_sources if customer else source_totals
        session = Session(start, stage, customer, country, dice.weighted(DEVICES, device_totals),
                          dice.weighted(SOURCES, totals), session_seed(seed_base, len(sessions)),
                          purchase_at, items)
        sessions.append(session)
        return session

    def random_start(day: int) -> int:
        """A start time on a day, busy hours more likely; the last day stops at 22:00."""
        hour = dice.weighted(hours, hour_totals)
        if day == last_day and hour >= 22:
            hour = dice.number(8, 21)
        return day_start(day) + hour * 3600 + dice.number(0, 3599)

    # 1. Purchases. Many of the shop's orders were placed on the website: the rest came
    #    by phone or email. A web purchase happens on the same day as real orders of the
    #    same customer, so you can join the purchase events to the orders.
    rates = settings.step_rates
    overall = rates[0] * rates[1] * rates[2] * rates[3]
    available = len(retail.customer_days) + len(retail.guest_orders)
    # Every student gets about the same number of rows, whatever their step rates.
    target_sessions = target_rows / rows_per_session(rates)
    web_share = min(0.92, target_sessions * overall / available)
    for customer, _day, utc, country, codes in retail.customer_days:
        if dice.chance(web_share):
            items = list(codes)
            dice.shuffle(items)
            cart = items[:min(len(items), 2 + dice.more(*MORE_BOUGHT))]
            new_session(5, customer, country, purchase_at=utc + dice.number(0, 59), items=tuple(cart))
    for utc, country, codes in retail.guest_orders:
        if dice.chance(web_share):
            items = list(codes)
            dice.shuffle(items)
            cart = items[:min(len(items), 2 + dice.more(*MORE_BOUGHT))]
            new_session(5, "", country, purchase_at=utc + dice.number(0, 59), items=tuple(cart))
    for session in sessions:
        session.start = session_events(session, retail)[0][0]
        if session.customer:
            calendar.add(session.customer, session.start, session.purchase_at)

    # 2. How many sessions stop at each step, worked back from the purchases.
    purchases = len(sessions)
    reached = [0, 0, 0, 0, purchases]
    for k in (3, 2, 1, 0):
        reached[k] = round(reached[k + 1] / rates[k])
    stops = []
    for k in range(4):
        stops += [k + 1] * (reached[k] - reached[k + 1])
    dice.shuffle(stops)

    # 3. Who the sessions without a purchase belong to.
    logged_in = round(settings.logged_in_share * len(stops))
    scale = min(1.0, target_rows / DEFAULT_ROWS)
    unknown_count = max(3, round(settings.unknown_accounts * scale))
    # A few hundred website accounts are missing from the orders file.
    free_ids = [str(n) for n in [*range(10_000, 12_346), *range(18_288, 20_000)]
                if str(n) not in retail.customer_ids]
    dice.shuffle(free_ids)
    unknown_sessions = []
    for account in free_ids[:unknown_count]:
        unknown_sessions += [account] * (1 + dice.more(0.5, 3))
    unknown_sessions = unknown_sessions[:logged_in // 3]
    customer_totals = running_totals(c.order_days + 2 for c in retail.customers)
    unknown_homes: dict[str, tuple[str, int, int]] = {}   # account -> (country, first day, last day)
    for account in unknown_sessions:
        if account not in unknown_homes:
            low = dice.number(first_day, last_day - 60)
            unknown_homes[account] = (dice.weighted(retail.countries, retail.country_totals),
                                      low, min(last_day, low + dice.number(30, 400)))

    def place(stage: int, customer: Customer | None, account: str = "") -> bool:
        """Give a logged-in session a time when that customer has no other session."""
        if customer is not None:
            # Customers browse the website around the time they order.
            account, country = customer.customer_id, customer.country
            low = max(first_day, customer.first_day - 30)
            high = min(last_day, customer.last_day + 60)
        else:
            country, low, high = unknown_homes[account]
        for attempt in range(8):
            known = calendar.by_customer.get(account)
            if attempt == 0 and known and dice.chance(0.08):
                # Some customers come back a little later.
                start = known[dice.number(0, len(known) - 1)][1] + SESSION_SPACING + dice.number(60, 5400)
            else:
                start = random_start(dice.number(low, high))
            end = start + LONGEST_SESSION
            if start // DAY + EPOCH == last_day and start % DAY >= 22 * 3600 or start // DAY + EPOCH > last_day:
                continue
            if calendar.free(account, start, end):
                calendar.add(account, start, end)
                new_session(stage, account, country, start=start)
                return True
        return False

    for i, stage in enumerate(stops):
        done = False
        if i < len(unknown_sessions):
            done = place(stage, None, unknown_sessions[i])
        elif i < logged_in:
            done = place(stage, dice.weighted(retail.customers, customer_totals))
        if not done:
            # A visitor who is not logged in.
            day = first_day + bisect_right(retail.day_totals, dice.rng.random() * retail.day_totals[-1])
            new_session(stage, "", dice.weighted(retail.countries, retail.country_totals),
                        start=random_start(min(day, last_day)))

    sessions.sort(key=lambda s: (s.start, s.seed))
    return sessions


# ---------------------------------------------------------------------------
# The events of one session
# ---------------------------------------------------------------------------

def pause(rng: random.Random, next_event: str) -> int:
    """Seconds between two events, by what happens next."""
    if next_event == "add_to_cart":
        return 5 + int(rng.random() * 115)
    if next_event == "begin_checkout":
        return 15 + int(rng.random() * 165)
    if next_event == "add_payment_info":
        return 20 + int(rng.random() * 220)
    if next_event == "purchase":
        return 8 + int(rng.random() * 82)
    roll = rng.random()
    if roll < 0.80:                       # most pages are read for seconds
        return 4 + int(rng.random() * rng.random() * 170)
    if roll < 0.97:                       # some for minutes
        return 120 + int(rng.random() * 480)
    return 600 + int(rng.random() * (LONGEST_PAUSE - 600))   # a long pause, under 30 minutes


def session_events(session: Session, retail: Retail) -> list[tuple[int, str, str]]:
    """The events of one session as (UTC seconds, event_name, stock_code), in time order.

    Each session has its own random numbers, so planning can look at a purchase
    session's length first and the writer makes exactly the same events later.
    """
    rng = random.Random(session.seed)

    def product() -> str:
        return retail.products[bisect_right(retail.product_totals,
                                            rng.random() * retail.product_totals[-1])]

    def extra(probability: float, cap: int) -> int:
        count = 0
        while count < cap and rng.random() < probability:
            count += 1
        return count

    if session.stage == 5:
        cart = list(session.items)
    elif session.stage >= 2:
        cart = [product() for _ in range(1 + extra(*MORE_IN_CART))]
    else:
        cart = []
    steps: list[tuple[str, str]] = []
    for code in cart:
        steps += [("view_item", code), ("add_to_cart", code)]
    # Extra product views go anywhere in between. Inserting keeps the order of the
    # steps already there, so every add_to_cart still comes after its own view.
    looks = extra(*MORE_VIEWS_ONLY) + 1 if session.stage == 1 else extra(*MORE_LOOKS)
    for _ in range(looks):
        steps.insert(int(rng.random() * (len(steps) + 1)), ("view_item", product()))
    for name in CART_STEPS[:max(0, session.stage - 2)]:
        steps.append((name, ""))

    events, clock = [], 0
    for i, (name, code) in enumerate(steps):
        if i:
            gap = pause(rng, name)
            if clock + gap > BUSY_UNTIL:
                gap = 3 + int(rng.random() * 10)
            clock += gap
        events.append((clock, name, code))
    shift = session.purchase_at - clock if session.stage == 5 else session.start
    return [(shift + t, name, code) for t, name, code in events]


# ---------------------------------------------------------------------------
# Writing and checking the file
# ---------------------------------------------------------------------------

def csv_field(text: str) -> str:
    """Quote a value only when CSV needs it (a comma, a quote or a line break)."""
    if any(ch in text for ch in ',"\n\r'):
        return '"' + text.replace('"', '""') + '"'
    return text


def event_lines(student: str, retail: Retail, target_rows: int) -> Iterator[str]:
    """Every line of web_events.csv after the header, in time order."""
    settings = student_settings(student)
    sessions = plan_sessions(student, retail, settings, target_rows)
    copies = Dice(f"{SEED_PREFIX}|{student}|copies")
    event_id = settings.event_id_start
    # Events wait here, earliest first, until no later session can start before them.
    waiting: list[tuple[int, int, int, str, str, str, str]] = []
    countries = {c: csv_field(c) for c in {s.country for s in sessions}}
    end = Session(start=2**62, stage=0, customer="", country="", device="", source="", seed=0)
    for index, session in enumerate([*sessions, end]):
        while waiting and waiting[0][0] < session.start:
            seconds, _, _, name, code, before, after = heapq.heappop(waiting)
            line = f"{event_id}{before}{time_text(seconds)},{name},{code}{after}"
            event_id += 1
            yield line
            # The tracking system sometimes sends an event twice.
            if copies.chance(settings.duplicate_rate):
                yield line
        if session is end:
            break
        session_id = settings.session_id_start + index
        before = f",{session_id},{session.customer},"
        after = f",{session.device},{countries[session.country]},{session.source}\n"
        for order, (seconds, name, code) in enumerate(session_events(session, retail)):
            heapq.heappush(waiting, (seconds, session_id, order, name, code, before, after))


def header_line() -> str:
    return ",".join(HEADER) + "\n"


def write_events(path: Path, lines: Iterator[str], limit: int | None = None) -> int:
    """Write the header and the lines (at most limit of them); return the number of rows."""
    part = path.with_name(path.name + ".part")
    rows = 0
    try:
        with part.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(header_line())
            for line in lines:
                if limit is not None and rows >= limit:
                    break
                handle.write(line)
                rows += 1
        part.replace(path)
    except BaseException:
        part.unlink(missing_ok=True)
        raise
    return rows


def first_problem(path: Path, student: str, retail: Retail, target_rows: int) -> str | None:
    """Re-read web_events.csv and compare it with what this student's settings make.

    Returns None when the file is right, or a sentence about the first problem.
    """
    if not path.exists():
        return f"{path.as_posix()} does not exist. Run the script without --check first."
    with path.open("rb") as handle:
        if b"\r\n" in handle.read(4096):
            return ("The file has Windows line endings, so it was opened and saved by another "
                    "program. Run the script again to get a fresh copy.")
    first_day = day_start(FIRST_DAY.toordinal())
    last_moment = time_text(day_start(LAST_DAY.toordinal()) + DAY - 1)
    expected = event_lines(student, retail, target_rows)
    rows = 0
    with path.open(encoding="utf-8", newline="") as handle:
        if handle.readline() != header_line():
            return f"The header is not {','.join(HEADER)}."
        for number, line in enumerate(handle, start=2):
            fields = line.rstrip("\n").split(",")
            if len(fields) != len(HEADER) and '"' not in line:
                return f"Line {number:,} has {len(fields)} columns, not {len(HEADER)}."
            if len(fields) >= 6:
                if fields[4] not in STEPS:
                    return f"Line {number:,}: event_name {fields[4]!r} is not one of {', '.join(STEPS)}."
                if not TIME_TEXT.fullmatch(fields[3]) or not (time_text(first_day) <= fields[3] <= last_moment):
                    return f"Line {number:,}: event_time {fields[3]!r} is not a time between 1 Dec 2009 and 9 Dec 2011."
                if (fields[5] == "") != (fields[4] in CART_STEPS):
                    return f"Line {number:,}: stock_code must be empty for {', '.join(CART_STEPS)} and filled for the others."
            if line != next(expected, None):
                return (f"Line {number:,} is not what the generator makes for student {student!r}. "
                        "Was the file made with another --student or --rows, or edited? Run the script again.")
            rows += 1
    if next(expected, None) is not None:
        return f"The file stops after {rows:,} rows, but the generator makes more. Run the script again."
    return None


# ---------------------------------------------------------------------------
# The command line
# ---------------------------------------------------------------------------

def student_id(text: str) -> str:
    """The student id in lower case: GitHub usernames ignore capital letters."""
    value = text.strip().lower()
    if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,38})", value):
        raise argparse.ArgumentTypeError(
            f"{text!r} does not look like a GitHub username (letters, digits and hyphens, at most 39).")
    return value


def row_count(text: str) -> int:
    value = int(text)
    if not 5_000 <= value <= 3_000_000:
        raise argparse.ArgumentTypeError("--rows must be between 5000 and 3000000.")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="make_events.py",
        description=("Make the ShopQuery web events (web_events.csv): two years of browsing\n"
                     "sessions on the Online Retail II shop, different for every student.\n"
                     "It needs the orders file from get_retail.py first (see --retail)\n"
                     "and takes about a minute."),
        epilog=("Examples:\n"
                "  uv run ~/pbi-kit/data/shop/make_events.py --student asha01\n"
                "  uv run ~/pbi-kit/data/shop/make_events.py --student asha01 --check\n"
                "The same --student always gives the same file."),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--student", required=True, type=student_id,
                        help="your student id: your GitHub username in lower case (required)")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT,
                        help="the folder to write web_events.csv into; it is created if it is missing "
                             "(default: ~/pbi-data/shopquery)")
    parser.add_argument("--retail", type=Path, default=DEFAULT_RETAIL,
                        help="the Online Retail II CSV that get_retail.py wrote "
                             "(default: ~/pbi-data/retail/online_retail_II.csv)")
    parser.add_argument("--check", action="store_true",
                        help="do not write anything: re-read web_events.csv in --out, compare every "
                             "row with what your student id makes, and print OK or the first problem")
    parser.add_argument("--sample", type=Path, metavar="FILE",
                        help=f"write only the first {SAMPLE_ROWS} rows to FILE (for a README example); "
                             "web_events.csv is not written")
    parser.add_argument("--rows", type=row_count, default=DEFAULT_ROWS,
                        help=f"about how many rows to make (default {DEFAULT_ROWS}); "
                             "a smaller number makes a smaller file for a quick try; "
                             "use the same number with --check")
    return parser


def load_retail(path: Path) -> Retail:
    """Read Online Retail II, or explain how to get it and stop."""
    if not path.is_file():
        raise SystemExit(
            f"The orders file is missing: {path.as_posix()}\n"
            "The web events use the real customers and orders of Online Retail II, so download it first\n"
            "(about 3 minutes):\n\n"
            "    uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail\n\n"
            "Then run this script again. If the file is somewhere else, add --retail <path to the CSV>.")
    started = time.perf_counter()
    print(f"Reading {path.as_posix()} ...", flush=True)
    retail = read_retail(path)
    print(f"  {retail.rows:,} order lines, {len(retail.customers):,} customers, "
          f"{len(retail.products):,} products ({time.perf_counter() - started:.1f} s)", flush=True)
    return retail


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    started = time.perf_counter()
    target = args.out / OUT_NAME
    if args.check:
        retail = load_retail(args.retail)
        print(f"Checking {target.as_posix()} for student {args.student} ...", flush=True)
        problem = first_problem(target, args.student, retail, args.rows)
        if problem:
            print(f"PROBLEM: {problem}")
            return 1
        print(f"OK ({time.perf_counter() - started:.1f} s)")
        return 0

    retail = load_retail(args.retail)
    lines = event_lines(args.student, retail, args.rows)
    if args.sample:
        args.sample.parent.mkdir(parents=True, exist_ok=True)
        rows = write_events(args.sample, lines, limit=SAMPLE_ROWS)
        print(f"Wrote {args.sample.as_posix()}: {rows} rows (a sample)")
        return 0

    args.out.mkdir(parents=True, exist_ok=True)
    print(f"Writing {target.as_posix()} for student {args.student} ...", flush=True)
    rows = write_events(target, lines)
    size = target.stat().st_size
    print(f"Wrote {target.as_posix()}: {rows:,} rows, {size / 1_000_000:.1f} MB "
          f"in {time.perf_counter() - started:.1f} s")
    # A quick check: read the file back and count the rows.
    with target.open(encoding="utf-8", newline="") as handle:
        header = handle.readline()
        back = sum(1 for _ in handle)
    if header != header_line() or back != rows:
        print(f"PROBLEM: read back {back:,} rows, expected {rows:,}. Run the script again.")
        return 1
    print(f"Check: header OK, {back:,} rows read back. For the full check add --check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
