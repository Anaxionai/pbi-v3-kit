#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Make made-up subscriber data for ChurnWatch (P10).

StudyLoop is a made-up learning app. People pay for it every month on one of
three plans. This script writes two and a half years of its history
(May 2024 to October 2026) as six CSV files:

    customers.csv  plans.csv  subscriptions.csv
    usage_monthly.csv  tickets.csv  payments.csv

Run it in Git Bash with your own student id (your GitHub username in lower case):

    uv run ~/pbi-kit/data/churnwatch/make_subscribers.py --student <your-id>

It writes into ~/pbi-data/churnwatch/ (change that with --out). The same
student id always gives exactly the same files, so your mentor can make your
data again. Two students get different numbers.

Every name, email address and phone number is made up. The email addresses use
the domains example.com, example.org and example.net, which exist only for
examples, and every phone number starts with +999, which is not a real country
code. No row belongs to a real person.

The script uses only the Python standard library: there is nothing to install.
README.md in this folder explains every file and column.
"""

from __future__ import annotations

import argparse
import calendar
import csv
import functools
import hashlib
import io
import math
import random
import sys
import time
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# The shape of the business and of the files
# ---------------------------------------------------------------------------

BUSINESS = "StudyLoop"
FIRST_MONTH = date(2024, 5, 1)  # the first month of the history
MONTH_COUNT = 30  # two and a half years: May 2024 to October 2026
LAST_DAY = date(2026, 10, 31)  # nothing happens after this day
DEFAULT_OUT = Path.home() / "pbi-data" / "churnwatch"

# plan_id, plan_name, monthly price in cents (whole numbers, so sums never drift)
PLANS = [("PL1", "Basic", 799), ("PL2", "Standard", 1299), ("PL3", "Premium", 1999)]
PLAN_MIX = {"PL1": 0.45, "PL2": 0.35, "PL3": 0.20}  # how often new customers pick each plan

REGIONS = {"North": 0.22, "South": 0.22, "East": 0.20, "West": 0.20, "Central": 0.16}
SMALL_REGION = "Islands"  # a region with very few customers
AGE_BANDS = {"18-24": 0.20, "25-34": 0.30, "35-44": 0.22, "45-54": 0.14, "55-64": 0.09, "65+": 0.05}
CHANNELS = {"search": 0.30, "social": 0.25, "app_store": 0.18, "referral": 0.15, "discount_offer": 0.12}
TICKET_CATEGORIES = {"billing": 0.28, "login": 0.24, "content": 0.18, "other": 0.12,
                     "video_playback": 0.06, "downloads": 0.06, "sync": 0.06}
CANCEL_REASONS = {"not_using": 0.30, "found_alternative": 0.22, "too_expensive": 0.18,
                  "other": 0.12, "technical_problems": 0.08}

FILES = {
    "customers.csv": ["customer_id", "signup_date", "region", "age_band", "acquisition_channel",
                      "full_name", "email", "phone"],
    "plans.csv": ["plan_id", "plan_name", "monthly_price"],
    "subscriptions.csv": ["subscription_id", "customer_id", "plan_id", "start_date", "end_date",
                          "status", "cancel_reason"],
    "usage_monthly.csv": ["customer_id", "month", "sessions", "minutes"],
    "tickets.csv": ["ticket_id", "customer_id", "opened_at", "category", "resolved_hours"],
    "payments.csv": ["payment_id", "customer_id", "month", "amount", "status"],
}
STATUSES = ("active", "paused", "cancelled", "expired")
PAYMENT_STATUSES = ("paid", "retried", "failed")

# Made-up names. The surnames are chosen to look fake on purpose: the privacy
# review in P10 is about columns like these, and no real person should appear.
FIRST_NAMES = ["Aiden", "Amara", "Arjun", "Bea", "Carlos", "Chen", "Dara", "Elif", "Emma", "Farah",
               "Femi", "Hana", "Ivan", "Jonas", "Kai", "Leila", "Liam", "Lucia", "Malik", "Maya",
               "Mei", "Nadia", "Noah", "Omar", "Priya", "Rafael", "Rosa", "Sami", "Sofia", "Tariq",
               "Uma", "Yara", "Yusuf", "Zoe"]
FAKE_SURNAMES = ["Example", "Sample", "Testwell", "Mockford", "Placeholder", "Fakeham", "Dummyworth",
                 "Madeupson", "Specimen", "Fictionby", "Nonesuch", "Pretendly", "Draftwood", "Notreal"]
EMAIL_DOMAINS = ["example.com", "example.org", "example.net"]  # reserved for examples (RFC 2606)
PHONE_PREFIX = "+999"  # not a real country code


# ---------------------------------------------------------------------------
# Random numbers that stay the same on every computer
# ---------------------------------------------------------------------------

class Dice:
    """Random numbers from a seed text, the same on every computer.

    Python promises that random() gives the same numbers for the same seed on
    every version, so every helper here is built on random() alone. The seed
    comes from SHA-256 of a text, never from the clock.
    """

    def __init__(self, seed_text: str) -> None:
        digest = hashlib.sha256(seed_text.encode("utf-8")).digest()
        self._rng = random.Random(int.from_bytes(digest[:8], "big"))

    def random(self) -> float:
        """A number from 0 up to (not including) 1."""
        return self._rng.random()

    def number(self, low: int, high: int) -> int:
        """A whole number from low to high, both included."""
        return low + int(self._rng.random() * (high - low + 1))

    def between(self, low: float, high: float, digits: int = 3) -> float:
        """A decimal number from low to high, rounded so it prints neatly."""
        return round(low + self._rng.random() * (high - low), digits)

    def chance(self, probability: float) -> bool:
        """True with the given probability, for example 0.25 for one in four."""
        return self._rng.random() < probability

    def pick(self, items):
        """One item from a list or a tuple."""
        return items[int(self._rng.random() * len(items))]

    def weighted(self, weights: dict):
        """One key of a dict, chosen in proportion to its value."""
        total = sum(weights.values())
        target = self._rng.random() * total
        for key, weight in weights.items():
            target -= weight
            if target < 0:
                return key
        return key  # only reached through rounding: the last key

    def poisson(self, mean: float) -> int:
        """A count of events (for example sessions in a month) with this average."""
        if mean <= 0:
            return 0
        if mean > 30:  # a normal curve is close enough and much faster
            return max(0, round(mean + math.sqrt(mean) * self.normal()))
        limit, count, product = math.exp(-mean), 0, self._rng.random()
        while product > limit:
            count += 1
            product *= self._rng.random()
        return count

    def normal(self) -> float:
        """A number from the bell curve with average 0 and spread 1."""
        u1 = 1.0 - self._rng.random()  # never 0, so log() is safe
        return math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * self._rng.random())

    def lognormal(self, median: float, spread: float) -> float:
        """A positive number around median, with a long tail to the right."""
        return median * math.exp(spread * self.normal())


# ---------------------------------------------------------------------------
# The settings that make each student's business different
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Settings:
    """Everything that differs between students. Only the mentor key prints these."""

    student: str
    customers: int
    base_hazard: float  # the usual chance that a customer cancels in a month
    faulty_plan: str
    fault_category: str
    fault_multiplier: float
    price_plan: str
    price_month: int  # index of the month (0 = May 2024) when the new price starts
    price_rise_cents: int
    price_shock: float
    discount_multiplier: float
    fail_rate: float
    retry_month: int
    retry_rescue: float
    tickets_faulty: float
    tickets_other: float
    skewed_age_band: str
    age_skew: float
    pause_rate: float
    resume_chance: float
    small_region_customers: int


def clean_id(student: str) -> str:
    """The student id as the script uses it: no spaces around it, small letters."""
    return student.strip().lower()


def settings_for(student: str, customers: int | None = None) -> Settings:
    """Draw this student's settings from their id.

    The settings use their own seed, so --customers changes the number of
    customers but never the planted features.
    """
    student = clean_id(student)
    dice = Dice(f"churnwatch-settings:{student}")
    plan_ids = [p[0] for p in PLANS]
    faulty = dice.pick(plan_ids)
    price_plan = dice.pick([p for p in plan_ids if p != faulty])
    price_month = dice.number(9, 20)  # between Feb 2025 and Jan 2026
    retry_month = dice.number(max(price_month + 4, 21), 26)  # between Feb and Jul 2026
    drawn = Settings(
        student=student,
        customers=dice.number(2400, 3600) * 10,
        base_hazard=dice.between(0.018, 0.026),
        faulty_plan=faulty,
        fault_category=dice.pick(["video_playback", "downloads", "sync"]),
        fault_multiplier=dice.between(1.8, 2.6, 2),
        price_plan=price_plan,
        price_month=price_month,
        price_rise_cents=dice.pick([100, 150, 200, 300]),
        price_shock=dice.between(2.0, 3.5, 2),
        discount_multiplier=dice.between(1.3, 1.8, 2),
        fail_rate=dice.between(0.015, 0.025),
        retry_month=retry_month,
        retry_rescue=dice.between(0.55, 0.75, 2),
        tickets_faulty=dice.between(1.8, 2.8, 2),
        tickets_other=dice.between(0.3, 0.5, 2),
        skewed_age_band=dice.pick(list(AGE_BANDS)),
        age_skew=dice.between(3.0, 4.5, 2),
        pause_rate=dice.between(0.010, 0.016),
        resume_chance=dice.between(0.60, 0.75, 2),
        small_region_customers=dice.number(6, 14),
    )
    if customers is not None:
        drawn = Settings(**{**drawn.__dict__, "customers": customers})
    return drawn


# ---------------------------------------------------------------------------
# Months and prices
# ---------------------------------------------------------------------------

@functools.cache  # remember each answer: the script asks for the same months many times
def month_start(index: int) -> date:
    """The first day of month number `index` (0 = May 2024)."""
    year = FIRST_MONTH.year + (FIRST_MONTH.month - 1 + index) // 12
    month = (FIRST_MONTH.month - 1 + index) % 12 + 1
    return date(year, month, 1)


@functools.cache
def days_in(index: int) -> int:
    """How many days month number `index` has."""
    first = month_start(index)
    return calendar.monthrange(first.year, first.month)[1]


@functools.cache
def month_text(index: int) -> str:
    """The first day of month number `index` as text, for example 2024-05-01."""
    return month_start(index).isoformat()


def month_index(day: date) -> int:
    """The month number of a date (0 = May 2024)."""
    return (day.year - FIRST_MONTH.year) * 12 + day.month - FIRST_MONTH.month


def price_cents(plan_id: str, month: int, settings: Settings) -> int:
    """What one month of a plan costs in a given month.

    One plan's price changes once during the history; from that month on,
    every customer on it pays the new price.
    """
    base = {p[0]: p[2] for p in PLANS}[plan_id]
    if plan_id == settings.price_plan and month >= settings.price_month:
        return base + settings.price_rise_cents
    return base


def money(cents: int) -> str:
    """Cents as a text amount with two decimals, for example 1299 -> 12.99."""
    return f"{cents // 100}.{cents % 100:02d}"


# ---------------------------------------------------------------------------
# Customers
# ---------------------------------------------------------------------------

@dataclass
class Customer:
    index: int
    signup: date
    region: str
    age_band: str
    channel: str
    plan_id: str
    engagement: str  # low, mid or high: how much this person uses the app (never written)
    session_mean: float
    session_length: float
    full_name: str = ""
    email: str = ""
    phone: str = ""


def signups_per_month(dice: Dice, total: int) -> list[int]:
    """Split the customers over the 30 months.

    Sign-ups grow over time, and every January is busier (new-year learning
    plans). The counts add up to exactly `total`.
    """
    weights = []
    for i in range(MONTH_COUNT):
        weight = (1.0 + i / (MONTH_COUNT - 1)) * dice.between(0.85, 1.15)
        if month_start(i).month == 1:
            weight *= 1.5
        weights.append(weight)
    shares = [total * w / sum(weights) for w in weights]
    counts = [int(s) for s in shares]
    leftovers = sorted(range(MONTH_COUNT), key=lambda i: shares[i] - counts[i], reverse=True)
    for i in leftovers[: total - sum(counts)]:
        counts[i] += 1
    return counts


def choose_plan(dice: Dice, age_band: str, settings: Settings) -> str:
    """The plan a new customer picks.

    People in one age band pick one of the plans more often than others do.
    """
    weights = dict(PLAN_MIX)
    if age_band == settings.skewed_age_band:
        weights[settings.faulty_plan] *= settings.age_skew
    return dice.weighted(weights)


def make_customers(dice: Dice, settings: Settings) -> list[Customer]:
    """Every customer, in sign-up order, with their made-up personal details."""
    customers: list[Customer] = []
    for month, count in enumerate(signups_per_month(dice, settings.customers)):
        for _ in range(count):
            signup = month_start(month) + timedelta(days=dice.number(0, days_in(month) - 1))
            age_band = dice.weighted(AGE_BANDS)
            engagement = dice.weighted({"low": 0.25, "mid": 0.50, "high": 0.25})
            level = {"low": 1.5, "mid": 7.0, "high": 16.0}[engagement]
            customers.append(Customer(
                index=0, signup=signup, region=dice.weighted(REGIONS), age_band=age_band,
                channel=dice.weighted(CHANNELS), plan_id=choose_plan(dice, age_band, settings),
                engagement=engagement, session_mean=dice.lognormal(level, 0.35),
                session_length=dice.between(8.0, 30.0, 1)))
    customers.sort(key=lambda c: c.signup)
    for number, customer in enumerate(customers, start=1):
        customer.index = number

    # A handful of customers live in a small region: few enough to recognise.
    for customer in sample(dice, customers, settings.small_region_customers):
        customer.region = SMALL_REGION

    used_emails: set[str] = set()
    for customer in customers:
        first, last = dice.pick(FIRST_NAMES), dice.pick(FAKE_SURNAMES)
        customer.full_name = f"{first} {last}"
        while True:
            email = f"{first}.{last}{dice.number(10, 9999)}@{dice.pick(EMAIL_DOMAINS)}".lower()
            if email not in used_emails:
                break
        used_emails.add(email)
        customer.email = email
        customer.phone = f"{PHONE_PREFIX} 555 {dice.number(0, 999):03d} {dice.number(0, 9999):04d}"
    return customers


def sample(dice: Dice, items: list, count: int) -> list:
    """`count` different items from a list, in a random order."""
    chosen: list = []
    pool = list(items)
    for _ in range(min(count, len(pool))):
        chosen.append(pool.pop(int(dice.random() * len(pool))))
    return chosen


# ---------------------------------------------------------------------------
# One customer's life: subscriptions, payments and monthly use
# ---------------------------------------------------------------------------

@dataclass
class Life:
    subscriptions: list = field(default_factory=list)  # [plan, start, end, status, reason]
    payments: list = field(default_factory=list)  # [month index, cents, status]
    usage: list = field(default_factory=list)  # [month index, sessions, minutes]
    active_spans: list = field(default_factory=list)  # (first day, last day) not paused


def cancel_chance(customer: Customer, month: int, tenure: int, settings: Settings) -> tuple[float, dict]:
    """The chance that this customer cancels in this month, and why they would.

    Several things raise or lower the chance. The reasons dict says how much of
    the chance comes from each kind of reason, so the cancel reason a customer
    gives fits what really happened to them.
    """
    core = settings.base_hazard
    core *= {"low": 1.7, "mid": 1.0, "high": 0.6}[customer.engagement]  # people who use it stay
    core *= 1.3 if tenure <= 2 else 1.0  # the first months are the riskiest
    if customer.channel == "discount_offer":  # people who came for a discount leave sooner
        core *= settings.discount_multiplier
    elif customer.channel == "referral":  # people a friend brought stay longer
        core *= 0.85

    # One plan has a fault in the app that makes its customers more likely to leave.
    fault = settings.fault_multiplier if customer.plan_id == settings.faulty_plan else 1.0
    # When a plan's price goes up, more of its customers leave for a few months.
    shock = 1.0
    if customer.plan_id == settings.price_plan:
        after = month - settings.price_month
        shock = {0: settings.price_shock, 1: 1 + (settings.price_shock - 1) * 0.5,
                 2: 1 + (settings.price_shock - 1) * 0.25}.get(after, 1.0)

    total = core * fault * shock
    reasons = {key: share * core for key, share in CANCEL_REASONS.items()}
    if customer.engagement == "low":
        reasons["not_using"] += core * 0.3
    reasons["technical_problems"] += core * (fault - 1.0)
    reasons["too_expensive"] += core * fault * (shock - 1.0)
    return total, reasons


def use_in_month(dice: Dice, customer: Customer, share: float, slowdown: float = 1.0) -> tuple[int, int]:
    """Sessions and minutes in one month. `share` is the part of the month subscribed."""
    sessions = dice.poisson(customer.session_mean * share * slowdown)
    minutes = round(sessions * customer.session_length * dice.between(0.7, 1.3))
    return sessions, minutes


def live(dice: Dice, customer: Customer, settings: Settings) -> Life:
    """Follow one customer month by month from sign-up to October 2026."""
    life = Life()
    start, start_month = customer.signup, month_index(customer.signup)
    first_month = start_month
    month = start_month
    while month < MONTH_COUNT:
        sub = [customer.plan_id, start, None, "active", ""]
        life.subscriptions.append(sub)
        span_start = start
        # The first month of a subscription: paid when they join, used from the start day.
        life.payments.append([month, price_cents(customer.plan_id, month, settings), "paid"])
        share = (days_in(month) - start.day + 1) / days_in(month)
        life.usage.append([month, *use_in_month(dice, customer, share)])
        month += 1
        ended = False
        while month < MONTH_COUNT:
            cents = price_cents(customer.plan_id, month, settings)
            # 1. Billing on the first days of the month. A card can fail.
            if dice.chance(settings.fail_rate):
                # From one month on, the company tries the card again a few days later.
                if month >= settings.retry_month and dice.chance(settings.retry_rescue):
                    life.payments.append([month, cents, "retried"])
                else:
                    life.payments.append([month, cents, "failed"])
                    end = month_start(month) + timedelta(days=dice.number(3, 9))
                    sub[2], sub[3] = end, "expired"
                    share = end.day / days_in(month)
                    life.usage.append([month, *use_in_month(dice, customer, share)])
                    life.active_spans.append((span_start, end))
                    return life
            else:
                life.payments.append([month, cents, "paid"])

            # 2. Does the customer cancel or pause this month?
            chance, reasons = cancel_chance(customer, month, month - first_month, settings)
            if dice.chance(chance):
                end = month_start(month) + timedelta(days=dice.number(0, days_in(month) - 1))
                reason = "" if dice.chance(0.18) else dice.weighted(reasons)  # some skip the survey
                sub[2], sub[3], sub[4] = end, "cancelled", reason
                # People who are about to leave use the app less in their last weeks.
                last = life.usage[-1]
                if last[0] == month - 1:
                    last[1], last[2] = last[1] // 2, last[2] // 2
                share = end.day / days_in(month)
                life.usage.append([month, *use_in_month(dice, customer, share, slowdown=0.3)])
                life.active_spans.append((span_start, end))
                return life
            if dice.chance(settings.pause_rate):
                end = month_start(month) + timedelta(days=dice.number(0, days_in(month) - 1))
                sub[2], sub[3] = end, "paused"
                share = end.day / days_in(month)
                life.usage.append([month, *use_in_month(dice, customer, share)])
                life.active_spans.append((span_start, end))
                ended = True
                break
            life.usage.append([month, *use_in_month(dice, customer, 1.0)])
            month += 1

        if not ended:  # still subscribed at the end of October 2026
            life.active_spans.append((span_start, LAST_DAY))
            return life
        # Paused: some come back one to three months later, on the same plan.
        if not dice.chance(settings.resume_chance):
            return life
        month += dice.number(1, 3)
        if month >= MONTH_COUNT:
            return life
        start = month_start(month) + timedelta(days=dice.number(0, days_in(month) - 1))
    return life


# ---------------------------------------------------------------------------
# Support tickets
# ---------------------------------------------------------------------------

def make_tickets(dice: Dice, customer: Customer, life: Life, settings: Settings) -> list[list]:
    """The support tickets one customer opens: [opened_at, category, resolved_hours]."""
    days = [(a, (b - a).days + 1) for a, b in life.active_spans]
    total_days = sum(n for _, n in days)
    tickets = []
    # Every plan gets some tickets about all sorts of things.
    count_general = dice.poisson(settings.tickets_other)
    # One plan has a fault that keeps producing tickets about one thing.
    count_fault = 0
    if customer.plan_id == settings.faulty_plan:
        count_fault = dice.poisson(settings.tickets_faulty - settings.tickets_other)
    for n in range(count_general + count_fault):
        category = dice.weighted(TICKET_CATEGORIES) if n < count_general else settings.fault_category
        offset = int(dice.random() * total_days)
        for first, length in days:
            if offset < length:
                day = first + timedelta(days=offset)
                break
            offset -= length
        opened = datetime(day.year, day.month, day.day, dice.number(7, 22), dice.number(0, 59),
                          dice.number(0, 59))
        median = 30.0 if category == settings.fault_category else 5.0
        hours = max(0.1, round(dice.lognormal(median, 0.85), 1))
        if opened + timedelta(hours=hours) > datetime(2026, 10, 31, 23, 59, 59):
            hours = None  # still open when the history ends
        tickets.append([opened, category, hours])
    return tickets


# ---------------------------------------------------------------------------
# Putting it all together
# ---------------------------------------------------------------------------

def generate(student: str, customers: int | None = None) -> dict[str, list[list[str]]]:
    """Build every file in memory: {file name: rows as lists of text}, header first."""
    settings = settings_for(student, customers)
    dice = Dice(f"churnwatch-data:{settings.student}:{settings.customers}")
    people = make_customers(dice, settings)

    subscriptions, usage, payments, tickets = [], [], [], []
    for customer in people:
        cid = f"C{customer.index:06d}"
        life = live(dice, customer, settings)
        for plan, start, end, status, reason in life.subscriptions:
            subscriptions.append([cid, plan, start.isoformat(), end.isoformat() if end else "",
                                  status, reason])
        for month, sessions, minutes in life.usage:
            usage.append([month, cid, sessions, minutes])
        for month, cents, status in life.payments:
            payments.append([month, cid, cents, status])
        for opened, category, hours in make_tickets(dice, customer, life, settings):
            tickets.append([opened, cid, category, hours])

    usage.sort(key=lambda r: (r[0], r[1]))
    payments.sort(key=lambda r: (r[0], r[1]))
    tickets.sort(key=lambda r: (r[0], r[1]))

    tables = {name: [header] for name, header in FILES.items()}
    tables["customers.csv"] += [[f"C{c.index:06d}", c.signup.isoformat(), c.region, c.age_band,
                                 c.channel, c.full_name, c.email, c.phone] for c in people]
    tables["plans.csv"] += [[pid, name, money(price_cents(pid, MONTH_COUNT - 1, settings))]
                            for pid, name, _ in PLANS]
    tables["subscriptions.csv"] += [[f"S{n:06d}", *row] for n, row in enumerate(subscriptions, 1)]
    tables["usage_monthly.csv"] += [[cid, month_text(m), str(s), str(mins)]
                                    for m, cid, s, mins in usage]
    tables["tickets.csv"] += [[f"T{n:06d}", cid, opened.strftime("%Y-%m-%d %H:%M:%S"), category,
                               "" if hours is None else f"{hours:.1f}"]
                              for n, (opened, cid, category, hours) in enumerate(tickets, 1)]
    tables["payments.csv"] += [[f"P{n:07d}", cid, month_text(m), money(cents), status]
                               for n, (m, cid, cents, status) in enumerate(payments, 1)]
    return tables


def to_csv_text(rows: list[list[str]]) -> str:
    """Rows as CSV text with LF line endings."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerows(rows)
    return buffer.getvalue()


def write_files(tables: dict, out: Path) -> list[tuple[str, int, int]]:
    """Write each file into `out` (overwriting only these six files)."""
    out.mkdir(parents=True, exist_ok=True)
    written = []
    for name, rows in tables.items():
        data = to_csv_text(rows).encode("utf-8")
        (out / name).write_bytes(data)
        written.append((name, len(rows) - 1, len(data)))
    return written


# ---------------------------------------------------------------------------
# --check: read the files back and compare them with what they should be
# ---------------------------------------------------------------------------

def read_csv(path: Path) -> list[list[str]]:
    """Every row of a CSV file, header first."""
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.reader(handle))


def first_problem(student: str, out: Path) -> str | None:
    """Check the files in `out`. Returns None when all is well, or the first problem."""
    files = {}
    for name, header in FILES.items():
        path = out / name
        if not path.exists():
            return f"{path} is missing: run the script without --check first"
        if b"\r\n" in path.read_bytes()[:4096]:
            return f"{name} has Windows line endings: was it saved again from Excel? Make it again."
        rows = read_csv(path)
        if not rows or rows[0] != header:
            return f"{name}: the header should be {','.join(header)}"
        files[name] = rows[1:]

    customer_ids = [r[0] for r in files["customers.csv"]]
    if len(set(customer_ids)) != len(customer_ids):
        return "customers.csv: a customer_id appears twice"
    known = set(customer_ids)
    plans = {r[0] for r in files["plans.csv"]}
    for name, key in [("subscriptions.csv", 0), ("tickets.csv", 0), ("payments.csv", 0)]:
        ids = [r[key] for r in files[name]]
        if len(set(ids)) != len(ids):
            return f"{name}: an id in the first column appears twice"
    for name, column in [("subscriptions.csv", 1), ("usage_monthly.csv", 0), ("tickets.csv", 1),
                         ("payments.csv", 1)]:
        for row in files[name]:
            if row[column] not in known:
                return f"{name}: customer_id {row[column]} is not in customers.csv"
    for row in files["subscriptions.csv"]:
        if row[2] not in plans:
            return f"subscriptions.csv: plan_id {row[2]} is not in plans.csv"
        if row[5] not in STATUSES:
            return f"subscriptions.csv: unknown status {row[5]}"
        if (row[4] == "") != (row[5] == "active"):
            return f"subscriptions.csv: {row[0]} has status {row[5]} and end_date '{row[4]}'"
    pairs = [(r[0], r[1]) for r in files["usage_monthly.csv"]]
    if len(set(pairs)) != len(pairs):
        return "usage_monthly.csv: a customer has two rows for the same month"
    if any(r[4] not in PAYMENT_STATUSES for r in files["payments.csv"]):
        return "payments.csv: a status is not paid, retried or failed"

    # Compare counts and totals with the data this student id should give.
    expected = generate(student, len(customer_ids))
    for name in FILES:
        if len(files[name]) != len(expected[name]) - 1:
            return (f"{name} has {len(files[name])} rows but --student {clean_id(student)} gives "
                    f"{len(expected[name]) - 1}: were the files made for another student id?")
    for name, column, label in [("payments.csv", 3, "amount"), ("usage_monthly.csv", 2, "sessions"),
                                ("usage_monthly.csv", 3, "minutes")]:
        got = round(sum(float(r[column]) for r in files[name]), 2)
        want = round(sum(float(r[column]) for r in expected[name][1:]), 2)
        if got != want:
            return f"{name}: the {label} column adds up to {got}, it should be {want}"
    return None


# ---------------------------------------------------------------------------
# The command line
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=f"Make made-up subscriber data for ChurnWatch (P10): {BUSINESS}, a learning app, "
                    "May 2024 to October 2026. Writes six CSV files. No row belongs to a real person.",
        epilog="Example: uv run ~/pbi-kit/data/churnwatch/make_subscribers.py --student asha01")
    parser.add_argument("--student", required=True,
                        help="your student id: your GitHub username in lower case. The same id always "
                             "gives the same files.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT,
                        help="the folder to write into (made if it is missing). "
                             "Default: ~/pbi-data/churnwatch")
    parser.add_argument("--check", action="store_true",
                        help="do not write anything: read the files in --out again and check row "
                             "counts, keys and totals against your student id. Prints OK or the "
                             "first problem.")
    parser.add_argument("--customers", type=int, default=None,
                        help="how many customers to make, from 200 to 60000. Default: a number "
                             "between 24000 and 36000 that comes from your student id. Use a "
                             "small number only to try things fast.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    student = clean_id(args.student)
    if not student:
        build_parser().error("--student needs your id, for example --student asha01")
    if args.customers is not None and not 200 <= args.customers <= 60000:
        build_parser().error("--customers must be between 200 and 60000")
    out = args.out.expanduser()

    began = time.perf_counter()
    if args.check:
        problem = first_problem(student, out)
        print("OK" if problem is None else f"Problem: {problem}")
        return 0 if problem is None else 1

    print(f"{BUSINESS} subscriber data for student {student}. Made up: no row belongs to a real person.")
    written = write_files(generate(student, args.customers), out)
    for name, rows, size in written:
        print(f"  {name:<19} {rows:>9,} rows {size / 1_000_000:>8.2f} MB")
    seconds = time.perf_counter() - began
    total_mb = sum(size for _, _, size in written) / 1_000_000
    print(f"Wrote 6 files ({total_mb:.1f} MB) to {out} in {seconds:.1f} s.")
    print("Check them with the same command plus --check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
