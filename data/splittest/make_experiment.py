# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Make the SplitTest data for P8: a checkout experiment and a year of shop orders.

Run it in Git Bash, with your own id (your GitHub username in lower case):

    uv run ~/pbi-kit/data/splittest/make_experiment.py --student <your-id>

It writes five CSV files into ~/pbi-data/splittest/:

    shop_orders.csv   week 1: one year of orders from two shops
    users.csv         week 2: everyone who reached the checkout during the test
    assignments.csv   week 2: which page (A = old, B = new) each user saw
    orders.csv        week 2: the orders those users placed
    events.csv        week 2: what each user did (checkout views, purchases, ...)

Everything is synthetic: this script makes it up from your id. The same id
always gives exactly the same files, on any computer. Another student's id
gives other numbers, so your answers are your own.

The script uses only the Python standard library, so there is nothing to install.
Read README.md in this folder for every column and option.
"""

from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import io
import math
import random
import re
import sys
import time
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# The fixed facts of the data (the same for every student)
# ---------------------------------------------------------------------------

DEFAULT_OUT = Path.home() / "pbi-data" / "splittest"

HEADERS: dict[str, list[str]] = {
    "users.csv": ["user_id", "signup_date", "device", "country_region", "is_returning", "last_month_spend"],
    "assignments.csv": ["user_id", "variant", "assigned_at"],
    "orders.csv": ["order_id", "user_id", "ordered_at", "order_value", "refunded"],
    "events.csv": ["user_id", "event_time", "event_name", "page_load_ms"],
    "shop_orders.csv": ["order_id", "store", "segment", "channel", "order_value", "ordered_at"],
}
FILE_NAMES = tuple(HEADERS)

# The experiment ran for three weeks, Monday 5 October to Sunday 25 October 2026.
# Refunds and support contacts are followed for 7 more days.
TEST_START = datetime(2026, 10, 5)
TEST_DAYS = 21
TEST_END = TEST_START + timedelta(days=TEST_DAYS)  # midnight after the last day
FOLLOW_UP_DAYS = 7

# What the business knew before the test (the README gives these two numbers
# for the sample-size task): about 12% of users who reach the checkout buy,
# and the team only cares about a lift of 1 percentage point or more.
BASELINE_CONVERSION = 0.12
MINIMUM_EFFECT = 0.01

DEVICES = ("mobile", "desktop", "tablet")
DEVICE_SHARE = (0.58, 0.34, 0.08)
REGIONS = ("North", "South", "East", "West", "Central")
REGION_SHARE = (0.24, 0.26, 0.17, 0.21, 0.12)
RETURNING_SHARE = 0.40

# How likely a user is to buy on the OLD page. Returning users buy more often
# than new ones, and desktop users more often than mobile users.
BASE_CONVERSION = {True: 0.18, False: 0.075}  # key: is_returning
DEVICE_CONVERSION = {"mobile": 0.80, "desktop": 1.40, "tablet": 1.00}
REPEAT_ORDER = {True: 0.10, False: 0.05}  # chance that a buyer orders twice

# Order values in rupees (the median order, before the spread).
DEVICE_ORDER_VALUE = {"mobile": 780.0, "desktop": 1050.0, "tablet": 920.0}
PAGE_LOAD_MEDIAN_MS = {"mobile": 1400.0, "desktop": 800.0, "tablet": 1100.0}

REFUND_RATE = 0.05  # share of orders refunded
SUPPORT_RATE = {True: 0.045, False: 0.025}  # key: did the user buy?

# Busy hours of the day (0 to 23): quiet at night, busiest in the evening.
HOUR_WEIGHTS = (1.0, 0.6, 0.4, 0.3, 0.3, 0.4, 0.7, 1.2, 1.6, 2.0, 2.2, 2.3,
                2.4, 2.3, 2.2, 2.3, 2.5, 2.8, 3.2, 3.6, 3.8, 3.4, 2.6, 1.7)

# Week 1: two shops, one year of orders (1 October 2025 to 30 September 2026).
STORES = ("City Centre", "Lakeside")
CHANNELS = ("online", "in_store")
SEGMENTS = ("new", "regular", "business")
SEGMENT_SHARE = (0.30, 0.60, 0.10)
SEGMENT_ORDER_VALUE = {"new": 420.0, "regular": 560.0, "business": 1400.0}  # median, in store
ONLINE_VALUE_FACTOR = 1.7  # how online order values compare with in-store ones
SHOP_START = date(2025, 10, 1)
SHOP_DAYS = 365
MONTH_WEIGHTS = {10: 1.3, 11: 1.2, 12: 1.1, 1: 0.9, 2: 0.85, 3: 0.95,
                 4: 0.9, 5: 0.95, 6: 0.9, 7: 0.9, 8: 1.0, 9: 1.05}

# The planted features are checked on every run of at least this many users.
# Below it (small practice runs) the data is too small to show them reliably.
MIN_USERS_FOR_CHECKS = 20_000
MIN_SHOP_ORDERS_FOR_CHECKS = 1_000
MAX_ATTEMPTS = 40

STUDENT_ID = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,38})")


# ---------------------------------------------------------------------------
# Random numbers that stay the same on every computer
# ---------------------------------------------------------------------------

class Dice:
    """Random numbers from a fixed seed.

    Python promises that random.Random(seed).random() gives the same numbers
    for the same seed on every version, so every helper here is built on
    random() alone. The seed comes from SHA-256 of a text such as
    "splittest:asha01:experiment:1", never from the clock.
    """

    def __init__(self, *parts: object) -> None:
        text = ":".join(str(part) for part in parts)
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        self.random = random.Random(int.from_bytes(digest[:8], "big")).random

    def uniform(self, low: float, high: float) -> float:
        """A decimal number between low and high."""
        return low + (high - low) * self.random()

    def number(self, low: int, high: int) -> int:
        """A whole number from low to high, both included."""
        return low + int(self.random() * (high - low + 1))

    def chance(self, probability: float) -> bool:
        """True with the given probability, for example 0.25 for one in four."""
        return self.random() < probability

    def pick(self, items):
        """One item from a list or a tuple, each equally likely."""
        return items[int(self.random() * len(items))]

    def index(self, cumulative: list[float]) -> int:
        """A position chosen by weight (cumulative holds running totals of the weights)."""
        position = bisect.bisect_right(cumulative, self.random() * cumulative[-1])
        return min(position, len(cumulative) - 1)

    def normal(self) -> float:
        """A number from the standard normal distribution (the Box-Muller method)."""
        u1 = 1.0 - self.random()  # never 0, so the log below is safe
        u2 = self.random()
        return math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)

    def lognormal(self, median: float, sigma: float) -> float:
        """A skewed positive number: most values near the median, a long tail of big ones."""
        return median * math.exp(sigma * self.normal())


def running_totals(weights) -> list[float]:
    """Running totals of a list of weights, for Dice.index()."""
    totals, total = [], 0.0
    for weight in weights:
        total += weight
        totals.append(total)
    return totals


DEVICE_CUM = running_totals(DEVICE_SHARE)
REGION_CUM = running_totals(REGION_SHARE)
HOUR_CUM = running_totals(HOUR_WEIGHTS)
SEGMENT_CUM = running_totals(SEGMENT_SHARE)


# ---------------------------------------------------------------------------
# Small statistics helpers (standard library only), used to check the data
# ---------------------------------------------------------------------------

def p_from_z(z: float) -> float:
    """Two-sided p-value of a z statistic."""
    return math.erfc(abs(z) / math.sqrt(2.0))


def p_from_chi2(x: float, df: int) -> float:
    """p-value of a chi-square statistic with df degrees of freedom."""
    if x <= 0:
        return 1.0
    half = x / 2.0
    if df % 2 == 0:
        term, total = 1.0, 1.0
        for k in range(1, df // 2):
            term *= half / k
            total += term
        return math.exp(-half) * total
    total = math.erfc(math.sqrt(half))
    term = math.sqrt(2.0 * x / math.pi) * math.exp(-half)
    for j in range(1, (df - 1) // 2 + 1):
        total += term
        term *= x / (2 * j + 1)
    return min(total, 1.0)


def two_proportions(hits_a: int, n_a: int, hits_b: int, n_b: int) -> tuple[float, float]:
    """B minus A for two shares, and the z statistic of the pooled test."""
    share_a, share_b = hits_a / n_a, hits_b / n_b
    pooled = (hits_a + hits_b) / (n_a + n_b)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b)) or 1e-12
    return share_b - share_a, (share_b - share_a) / se


def chi2_table(rows: list[tuple[int, int]]) -> float:
    """p-value of the chi-square test of independence for a table with 2 columns."""
    col_a = sum(r[0] for r in rows)
    col_b = sum(r[1] for r in rows)
    total = col_a + col_b
    x = 0.0
    for a, b in rows:
        row_total = a + b
        for observed, col_total in ((a, col_a), (b, col_b)):
            expected = row_total * col_total / total
            if expected > 0:
                x += (observed - expected) ** 2 / expected
    return p_from_chi2(x, len(rows) - 1)


def split_p(n_a: int, n_b: int) -> float:
    """p-value of the sample-ratio check: is a split this uneven likely if it was meant to be 50/50?"""
    expected = (n_a + n_b) / 2
    x = ((n_a - expected) ** 2 + (n_b - expected) ** 2) / expected
    return p_from_chi2(x, 1)


# ---------------------------------------------------------------------------
# The plan: what is true for one student (made from the id, never printed)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Plan:
    """The per-student settings. The mentor key prints them; this script never does."""

    student: str
    users: int  # how many users reach the checkout
    true_effect: float  # what the new page really does to conversion (0.012 = +1.2 points)
    trap: str  # one of TRAPS
    trap_detail: str  # which device, segment or metric the trap touches
    trap_size: float  # how strong it is (its meaning depends on the trap)
    shop_orders: int
    online_store: str  # the shop with more online orders
    online_share: tuple[float, float]  # online share of orders: (online_store, other store)
    other_store_premium: float  # how much more the other store's orders are worth in the same channel
    bulk_orders: int  # very large orders in one week


TRAPS = ("sample_ratio", "segment_flip", "novelty", "guardrail")


def normalise_student(text: str) -> str:
    """The student id in lower case without spaces, or an error for a bad id."""
    student = text.strip().lower()
    if not STUDENT_ID.fullmatch(student):
        raise SystemExit(f"--student must be your GitHub username (letters, digits and '-'), not {text!r}")
    return student


def make_plan(student: str) -> Plan:
    """Draw one student's settings from the id."""
    dice = Dice("splittest", student, "plan")
    users = dice.number(40_000, 80_000)
    trap = dice.pick(TRAPS)
    # Each trap comes with a range for the true effect, so that across the
    # class the true effect runs from a small loss to a clear win.
    if trap == "sample_ratio":
        detail = dice.pick(("mobile", "desktop"))
        size = dice.uniform(0.16, 0.22) if detail == "mobile" else dice.uniform(0.30, 0.38)
        effect = dice.uniform(-0.005, 0.003)
    elif trap == "segment_flip":
        detail = dice.pick(("device", "is_returning"))
        size = dice.uniform(0.70, 0.74) if detail == "device" else dice.uniform(0.60, 0.64)
        effect = dice.uniform(-0.010, -0.005)
    elif trap == "novelty":
        detail = "first_3_days"
        size = dice.uniform(0.06, 0.09)
        effect = dice.uniform(-0.003, 0.003)
    else:
        detail = dice.pick(("refunds", "support_contacts"))
        size = dice.uniform(0.03, 0.05) if detail == "refunds" else dice.uniform(0.010, 0.016)
        effect = dice.uniform(0.012, 0.022)
    effect = round(effect * 2000) / 2000  # to the nearest 0.05 percentage points

    # Week 1 (planted): how the two shops differ, in total and inside each channel.
    online_store = dice.pick(STORES)
    online_x = dice.uniform(0.55, 0.65)
    premium = dice.uniform(0.08, 0.12)
    overall_ratio = dice.uniform(1.02, 1.045)
    # Choose the other shop's online share so that the overall comparison
    # of the two shops comes out at overall_ratio.
    mix_x = 1 + (ONLINE_VALUE_FACTOR - 1) * online_x
    online_y = (mix_x / (overall_ratio * (1 + premium)) - 1) / (ONLINE_VALUE_FACTOR - 1)
    return Plan(student, users, effect, trap, detail, round(size, 4),
                dice.number(12_000, 18_000), online_store, (round(online_x, 4), round(online_y, 4)),
                round(premium, 4), dice.number(8, 14))


# ---------------------------------------------------------------------------
# Week 2: the checkout experiment, one user at a time
# ---------------------------------------------------------------------------

@dataclass(slots=True)
class Order:
    at: datetime
    value: float
    refunded_at: datetime | None


@dataclass(slots=True)
class User:
    device: str
    region: str
    returning: bool
    spend: float
    signup: date
    day: int  # 0 = the first day of the test
    variant: str
    views: list[datetime] = field(default_factory=list)
    page_loads: list[int] = field(default_factory=list)
    orders: list[Order] = field(default_factory=list)
    support_at: datetime | None = None
    user_id: str = ""


def day_weights(dice: Dice) -> list[float]:
    """How busy each day of the test is: weekends are busier, and the launch
    was announced in a newsletter, so the first 3 days are busier too."""
    weights = []
    for day in range(TEST_DAYS):
        weight = dice.uniform(0.9, 1.1)
        if (TEST_START + timedelta(days=day)).weekday() >= 5:
            weight *= 1.2
        if day < 3:
            weight *= 1.5
        weights.append(weight)
    return weights


def time_of_day(dice: Dice) -> int:
    """Seconds after midnight, busiest in the evening."""
    return dice.index(HOUR_CUM) * 3600 + dice.number(0, 3599)


def last_month_spend(dice: Dice, returning: bool) -> float:
    """Rupees the user spent in the month before the test (0 for new users)."""
    if not returning or dice.chance(0.25):
        return 0.0
    return round(min(dice.lognormal(1500, 0.9), 60_000), 2)


def chance_of_b(plan: Plan, device: str, returning: bool) -> float:
    """The chance that a user is put on the new page (B). It should be 0.5 for everyone."""
    if plan.trap == "segment_flip":
        # Planted: in some data sets the split is not even inside one segment.
        if plan.trap_detail == "device":
            high = plan.trap_size
            if device == "desktop":
                return high
            if device == "mobile":
                return (0.5 - DEVICE_SHARE[1] * high - DEVICE_SHARE[2] * 0.5) / DEVICE_SHARE[0]
            return 0.5
        high = plan.trap_size
        return high if returning else (0.5 - RETURNING_SHARE * high) / (1 - RETURNING_SHARE)
    return 0.5


def conversion_chance(plan: Plan, dice: Dice, variant: str, device: str, returning: bool, day: int) -> float:
    """The chance that this user buys during the test."""
    chance = BASE_CONVERSION[returning] * DEVICE_CONVERSION[device] * dice.uniform(0.7, 1.3)
    if variant == "B":
        chance += plan.true_effect
        if plan.trap == "novelty" and day < 3:
            # Planted: how the effect behaves over time differs between data sets.
            chance += plan.trap_size * (1.0, 0.8, 0.6)[day]
    return min(max(chance, 0.002), 0.95)


def lost_from_log(plan: Plan, dice: Dice, variant: str, device: str, bought: bool) -> bool:
    """True if this user never made it into the experiment log.

    Planted: in some data sets, logging failed for some visitors who left
    without buying.
    """
    return (plan.trap == "sample_ratio" and variant == "B" and device == plan.trap_detail
            and not bought and dice.chance(plan.trap_size))


def refund_rate(plan: Plan, variant: str) -> float:
    if plan.trap == "guardrail" and plan.trap_detail == "refunds" and variant == "B":
        return REFUND_RATE + plan.trap_size
    return REFUND_RATE


def support_rate(plan: Plan, variant: str, bought: bool) -> float:
    if plan.trap == "guardrail" and plan.trap_detail == "support_contacts" and variant == "B":
        return SUPPORT_RATE[bought] + plan.trap_size
    return SUPPORT_RATE[bought]


def order_value(dice: Dice, device: str, returning: bool, spend: float) -> float:
    """Rupees for one order: skewed, higher on desktop, for returning users
    and for users who spent more last month. The new page does not change it."""
    median = DEVICE_ORDER_VALUE[device] * (1.12 if returning else 1.0) * (1 + 0.08 * math.log1p(spend / 1000))
    return round(max(dice.lognormal(median, 0.6), 99.0), 2)


def later_view(dice: Dice, start: datetime) -> datetime:
    """Another visit to the checkout, after start and before the test ends."""
    seconds = int(dice.uniform(300, 6 * 86400))
    when = start + timedelta(seconds=seconds)
    if when >= TEST_END:
        room = int((TEST_END - start).total_seconds()) - 1
        when = start + timedelta(seconds=int(dice.uniform(0, max(room, 0))))
    return when


def simulate_experiment(plan: Plan, n_users: int, attempt: int) -> list[User]:
    """Make every user who reached the checkout, with everything they did."""
    dice = Dice("splittest", plan.student, "experiment", attempt)
    day_cum = running_totals(day_weights(dice))
    users: list[User] = []
    for _ in range(n_users):
        returning = dice.chance(RETURNING_SHARE)
        device = DEVICES[dice.index(DEVICE_CUM)]
        region = REGIONS[dice.index(REGION_CUM)]
        spend = last_month_spend(dice, returning)
        day = dice.index(day_cum)
        assigned_at = TEST_START + timedelta(days=day, seconds=time_of_day(dice))
        variant = "B" if dice.chance(chance_of_b(plan, device, returning)) else "A"
        bought = dice.chance(conversion_chance(plan, dice, variant, device, returning, day))
        if lost_from_log(plan, dice, variant, device, bought):
            continue
        if returning:
            signup = TEST_START.date() - timedelta(days=dice.number(30, 1000))
        else:
            signup = assigned_at.date() - timedelta(days=dice.number(0, 3))
        user = User(device, region, returning, spend, signup, day, variant)

        n_orders = (2 if dice.chance(REPEAT_ORDER[returning]) else 1) if bought else 0
        n_views = 1
        while n_views < 6 and dice.chance(0.38):
            n_views += 1
        if n_orders == 2:
            n_views = max(n_views, 2)
        user.views = sorted([assigned_at] + [later_view(dice, assigned_at) for _ in range(n_views - 1)])
        user.page_loads = [int(max(dice.lognormal(PAGE_LOAD_MEDIAN_MS[device], 0.45), 150)) for _ in user.views]

        if n_orders:
            first = 0 if dice.chance(0.7) else dice.number(0, len(user.views) - 1)
            chosen = [0, len(user.views) - 1] if n_orders == 2 else [first]
            for view_index in chosen:
                at = user.views[view_index] + timedelta(seconds=dice.number(90, 1500))
                refunded = None
                if dice.chance(refund_rate(plan, variant)):
                    refunded = at + timedelta(seconds=int(dice.uniform(86400, 6 * 86400)))
                user.orders.append(Order(at, order_value(dice, device, returning, spend), refunded))
        if dice.chance(support_rate(plan, variant, bought)):
            seen = dice.pick(user.views)
            user.support_at = seen + timedelta(seconds=int(dice.uniform(3600, 72 * 3600)))
        users.append(user)

    # User ids: 6-digit numbers in a scrambled order (a fixed shuffle of 100000-999999).
    step = dice.pick((7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)) * 1009
    offset = dice.number(0, 899_999)
    for k, user in enumerate(users):
        user.user_id = f"U{(step * k + offset) % 900_000 + 100_000}"
    return users


def experiment_problems(plan: Plan, users: list[User]) -> list[str]:
    """Check that this student's data shows what was planted, and nothing else.

    The checks are the ones taught in P8: the sample-ratio check, balance
    tables, a test of B against A, the lift by day and the guardrail tests.
    """
    count = {"A": 0, "B": 0}
    buyers = {"A": 0, "B": 0}
    orders = {"A": 0, "B": 0}
    refunds = {"A": 0, "B": 0}
    support = {"A": 0, "B": 0}
    loads = {(d, v): [0, 0.0, 0.0] for d in DEVICES for v in "AB"}
    by_device = {(d, v): [0, 0] for d in DEVICES for v in "AB"}
    by_returning = {(r, v): [0, 0] for r in (True, False) for v in "AB"}
    by_period = {(early, v): [0, 0] for early in (True, False) for v in "AB"}
    for u in users:
        v = u.variant
        bought = 1 if u.orders else 0
        count[v] += 1
        buyers[v] += bought
        orders[v] += len(u.orders)
        refunds[v] += sum(1 for o in u.orders if o.refunded_at)
        support[v] += 1 if u.support_at else 0
        load = loads[(u.device, v)]
        for ms in u.page_loads:
            load[0] += 1
            load[1] += ms
            load[2] += ms * ms
        for table, key in ((by_device, u.device), (by_returning, u.returning), (by_period, u.day < 3)):
            table[(key, v)][0] += 1
            table[(key, v)][1] += bought

    problems = []
    diff, z = two_proportions(buyers["A"], count["A"], buyers["B"], count["B"])
    if not (diff > 0 and p_from_z(z) < 0.05):
        problems.append("the overall B-A lift is not a significant win")

    p_split = split_p(count["A"], count["B"])
    if plan.trap == "sample_ratio":
        if p_split >= 0.001:
            problems.append("the planted split problem is too weak")
    elif p_split < 0.05:
        problems.append("the overall split is uneven by chance")

    p_device = chi2_table([(by_device[(d, "A")][0], by_device[(d, "B")][0]) for d in DEVICES])
    p_returning = chi2_table([(by_returning[(r, "A")][0], by_returning[(r, "B")][0]) for r in (True, False)])
    planted_device = plan.trap == "sample_ratio" or (plan.trap == "segment_flip" and plan.trap_detail == "device")
    planted_returning = plan.trap == "segment_flip" and plan.trap_detail == "is_returning"
    if planted_device and p_device >= 0.001:
        problems.append("the planted device imbalance is too weak")
    if not planted_device and p_device < 0.05:
        problems.append("devices are unbalanced by chance")
    if planted_returning and p_returning >= 0.001:
        problems.append("the planted returning imbalance is too weak")
    if not planted_returning and p_returning < 0.05:
        problems.append("returning users are unbalanced by chance")

    if plan.trap == "segment_flip":
        keys = ("mobile", "desktop") if plan.trap_detail == "device" else (True, False)
        table = by_device if plan.trap_detail == "device" else by_returning
        for key in keys:
            a, b = table[(key, "A")], table[(key, "B")]
            if b[1] / b[0] - a[1] / a[0] >= 0:
                problems.append(f"segment {key} does not flip")

    early = [by_period[(True, v)] for v in "AB"]
    late = [by_period[(False, v)] for v in "AB"]
    d_early = early[1][1] / early[1][0] - early[0][1] / early[0][0]
    d_late = late[1][1] / late[1][0] - late[0][1] / late[0][0]
    se = math.sqrt(sum(c[1] / c[0] * (1 - c[1] / c[0]) / c[0] for c in early + late))
    z_period = (d_early - d_late) / se
    if plan.trap == "novelty":
        if z_period < 3:
            problems.append("the planted early lift is too weak")
    elif abs(z_period) >= 1.96:
        problems.append("the lift changes over time by chance")

    _, z_refund = two_proportions(refunds["A"], orders["A"], refunds["B"], orders["B"])
    _, z_support = two_proportions(support["A"], count["A"], support["B"], count["B"])
    for metric, z_metric in (("refunds", z_refund), ("support_contacts", z_support)):
        planted = plan.trap == "guardrail" and plan.trap_detail == metric
        if planted and z_metric < 3:
            problems.append(f"the planted {metric} change is too weak")
        if not planted and abs(z_metric) >= 1.96:
            problems.append(f"{metric} differ by chance")

    # Page load is compared inside each device, because devices load at different speeds.
    for device in DEVICES:
        n, mean, var = {}, {}, {}
        for v in "AB":
            count_, total, squares = loads[(device, v)]
            n[v], mean[v] = count_, total / count_
            var[v] = squares / count_ - mean[v] ** 2
        z_load = (mean["B"] - mean["A"]) / math.sqrt(var["A"] / n["A"] + var["B"] / n["B"])
        if abs(z_load) >= 2.58:
            problems.append(f"page load on {device} differs by chance")
    return problems


def experiment_files(users: list[User], dice: Dice) -> dict[str, str]:
    """Turn the users into the four CSV files of week 2."""
    first_order_number = dice.number(1_000_000, 4_000_000)
    all_orders = sorted(((o.at, u.user_id, o) for u in users for o in u.orders), key=lambda t: (t[0], t[1]))
    order_rows = []
    for number, (at, user_id, order) in enumerate(all_orders, start=first_order_number):
        order_rows.append([f"O{number}", user_id, at.isoformat(sep=" "), f"{order.value:.2f}",
                           "true" if order.refunded_at else "false"])

    user_rows = sorted(
        [u.user_id, u.signup.isoformat(), u.device, u.region, "true" if u.returning else "false", f"{u.spend:.2f}"]
        for u in users)
    assignment_rows = sorted((u.views[0], u.user_id, u.variant) for u in users)
    assignment_rows = [[user_id, variant, at.isoformat(sep=" ")] for at, user_id, variant in assignment_rows]

    rank = {"checkout_view": 0, "purchase": 1, "support_contact": 2, "refund": 3}
    events = []
    for u in users:
        for at, ms in zip(u.views, u.page_loads):
            events.append((at, u.user_id, "checkout_view", str(ms)))
        for o in u.orders:
            events.append((o.at, u.user_id, "purchase", ""))
            if o.refunded_at:
                events.append((o.refunded_at, u.user_id, "refund", ""))
        if u.support_at:
            events.append((u.support_at, u.user_id, "support_contact", ""))
    events.sort(key=lambda e: (e[0], e[1], rank[e[2]]))
    event_rows = [[user_id, at.isoformat(sep=" "), name, ms] for at, user_id, name, ms in events]

    return {
        "users.csv": to_csv("users.csv", user_rows),
        "assignments.csv": to_csv("assignments.csv", assignment_rows),
        "orders.csv": to_csv("orders.csv", order_rows),
        "events.csv": to_csv("events.csv", event_rows),
    }


# ---------------------------------------------------------------------------
# Week 1: a year of orders from two shops
# ---------------------------------------------------------------------------

def shop_day_weights() -> list[float]:
    """How busy each day of the year is: by month, and busier at weekends."""
    weights = []
    for k in range(SHOP_DAYS):
        day = SHOP_START + timedelta(days=k)
        weights.append(MONTH_WEIGHTS[day.month] * (1.2 if day.weekday() >= 5 else 1.0))
    return weights


SHOP_DAY_CUM = running_totals(shop_day_weights())
# Planted for week 1: a handful of very large orders, all in one week of
# October 2025. Week 1 asks you to find them and explain them from the data.
BULK_WEEK_START = date(2025, 10, 13)
BULK_LOW, BULK_HIGH = 60_000, 150_000  # rupees; ordinary orders stay far below BULK_LOW


def simulate_shop(plan: Plan, n_orders: int, attempt: int) -> list[tuple]:
    """Make one year of orders: (ordered_at, store, segment, channel, value, is_bulk)."""
    dice = Dice("splittest", plan.student, "shop", attempt)
    other_store = STORES[1] if plan.online_store == STORES[0] else STORES[0]
    online_share = {plan.online_store: plan.online_share[0], other_store: plan.online_share[1]}
    store_split = dice.uniform(0.46, 0.54)
    n_bulk = min(plan.bulk_orders, n_orders // 500)
    rows = []
    for _ in range(n_orders - n_bulk):
        store = STORES[0] if dice.chance(store_split) else STORES[1]
        channel = "online" if dice.chance(online_share[store]) else "in_store"
        segment = SEGMENTS[dice.index(SEGMENT_CUM)]
        median = SEGMENT_ORDER_VALUE[segment]
        if channel == "online":
            median *= ONLINE_VALUE_FACTOR
        if store == other_store:
            median *= 1 + plan.other_store_premium
        value = round(max(dice.lognormal(median, 0.7), 49.0), 2)
        day = SHOP_START + timedelta(days=dice.index(SHOP_DAY_CUM))
        rows.append((shop_time(dice, day, channel), store, segment, channel, value, False))
    for k in range(n_bulk):
        store = STORES[k % 2]  # spread evenly over the two shops and the two channels
        channel = CHANNELS[(k // 2) % 2]
        day = BULK_WEEK_START + timedelta(days=dice.number(0, 6))
        value = round(dice.uniform(BULK_LOW, BULK_HIGH), 2)
        rows.append((shop_time(dice, day, channel), store, "business", channel, value, True))
    rows.sort(key=lambda r: (r[0], r[1]))
    return rows


def shop_time(dice: Dice, day: date, channel: str) -> datetime:
    """A time on that day: the shops open 10:00 to 21:00, online is any time."""
    if channel == "in_store":
        seconds = dice.number(10 * 3600, 21 * 3600 - 1)
    else:
        seconds = time_of_day(dice)
    return datetime(day.year, day.month, day.day) + timedelta(seconds=seconds)


def shop_problems(plan: Plan, rows: list[tuple]) -> list[str]:
    """Check the week-1 features: the online-heavy shop is a little ahead
    overall, and behind in each channel, with and without the bulk orders;
    and the bulk orders stand well apart from ordinary orders."""
    problems = []
    largest_ordinary = max(value for *_, value, bulk in rows if not bulk)
    if largest_ordinary >= BULK_LOW / 2:
        problems.append(f"an ordinary order of {largest_ordinary:.2f} is too close to the bulk orders")
    for keep_bulk in (True, False):
        totals: dict[tuple, list[float]] = {}
        for _, store, _, channel, value, bulk in rows:
            if bulk and not keep_bulk:
                continue
            for key in ((store, "all"), (store, channel)):
                t = totals.setdefault(key, [0, 0.0])
                t[0] += 1
                t[1] += value
        mean = {key: t[1] / t[0] for key, t in totals.items()}
        other = STORES[1] if plan.online_store == STORES[0] else STORES[0]
        x, y = plan.online_store, other
        ratio = mean[(x, "all")] / mean[(y, "all")]
        if not 1.0 < ratio < 1.07:
            problems.append(f"overall ratio {ratio:.3f} (bulk kept: {keep_bulk})")
        for channel in CHANNELS:
            if mean[(x, channel)] >= mean[(y, channel)]:
                problems.append(f"{channel} does not flip (bulk kept: {keep_bulk})")
    return problems


def shop_file(rows: list[tuple], dice: Dice) -> str:
    first = dice.number(100_000, 400_000)
    out = [[f"S{first + k}", store, segment, channel, f"{value:.2f}", at.isoformat(sep=" ")]
           for k, (at, store, segment, channel, value, _) in enumerate(rows)]
    return to_csv("shop_orders.csv", out)


# ---------------------------------------------------------------------------
# Putting it together
# ---------------------------------------------------------------------------

def to_csv(name: str, rows: list[list[str]]) -> str:
    """CSV text with a header row and LF line endings."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(HEADERS[name])
    writer.writerows(rows)
    return buffer.getvalue()


def build(student: str, users: int | None = None, shop_orders: int | None = None) -> tuple[Plan, dict[str, str]]:
    """Make all five files in memory for one student. Returns the plan and {file name: CSV text}.

    If a draw does not show the planted features clearly (this happens now and
    then by chance), the next attempt is used. The attempts are numbered, so
    the result is still the same every time.
    """
    plan = make_plan(normalise_student(student))
    n_users = users or plan.users
    n_shop = shop_orders or plan.shop_orders

    for attempt in range(1, MAX_ATTEMPTS + 1):
        people = simulate_experiment(plan, n_users, attempt)
        if n_users < MIN_USERS_FOR_CHECKS or not experiment_problems(plan, people):
            break
    files = experiment_files(people, Dice("splittest", plan.student, "ids", attempt))

    for attempt in range(1, MAX_ATTEMPTS + 1):
        shop = simulate_shop(plan, n_shop, attempt)
        if n_shop < MIN_SHOP_ORDERS_FOR_CHECKS or not shop_problems(plan, shop):
            break
    files["shop_orders.csv"] = shop_file(shop, Dice("splittest", plan.student, "shop-ids", attempt))
    return plan, {name: files[name] for name in FILE_NAMES}


# ---------------------------------------------------------------------------
# --check: read the files back and look for problems
# ---------------------------------------------------------------------------

def read_csv(path: Path) -> tuple[list[str], list[list[str]]]:
    data = path.read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        raise ValueError("starts with a byte-order mark")
    if b"\r" in data:
        raise ValueError("has Windows (CRLF) line endings; the script writes LF")
    rows = list(csv.reader(io.StringIO(data.decode("utf-8"))))
    return rows[0], rows[1:]


def first_problem(folder: Path, expected: dict[str, str]) -> str | None:
    """The first problem in the folder's files, or None if all is well."""
    tables = {}
    for name, text in expected.items():
        path = folder / name
        if not path.exists():
            return f"{name} is missing from {folder}"
        try:
            header, rows = read_csv(path)
        except (ValueError, UnicodeDecodeError) as error:
            return f"{name} {error}"
        if header != HEADERS[name]:
            return f"{name}: the header is {header}, expected {HEADERS[name]}"
        want = text.count("\n") - 1
        if len(rows) != want:
            return f"{name}: {len(rows)} rows, expected {want}"
        tables[name] = rows

    users = {r[0] for r in tables["users.csv"]}
    if len(users) != len(tables["users.csv"]):
        return "users.csv: a user_id appears twice"
    assigned = [r[0] for r in tables["assignments.csv"]]
    if len(set(assigned)) != len(assigned) or set(assigned) != users:
        return "assignments.csv: every user must have exactly one assignment"
    if {r[1] for r in tables["assignments.csv"]} - {"A", "B"}:
        return "assignments.csv: variant must be A or B"
    order_ids = [r[0] for r in tables["orders.csv"]]
    if len(set(order_ids)) != len(order_ids):
        return "orders.csv: an order_id appears twice"
    if {r[1] for r in tables["orders.csv"]} - users:
        return "orders.csv: an order belongs to an unknown user"
    if {r[0] for r in tables["events.csv"]} - users:
        return "events.csv: an event belongs to an unknown user"
    purchases = sum(1 for r in tables["events.csv"] if r[2] == "purchase")
    if purchases != len(order_ids):
        return f"events.csv: {purchases} purchase events for {len(order_ids)} orders"
    shop_ids = [r[0] for r in tables["shop_orders.csv"]]
    if len(set(shop_ids)) != len(shop_ids):
        return "shop_orders.csv: an order_id appears twice"

    for name, column in (("orders.csv", 3), ("shop_orders.csv", 4)):
        got = round(sum(float(r[column]) for r in tables[name]), 2)
        want_rows = list(csv.reader(io.StringIO(expected[name])))[1:]
        want = round(sum(float(r[column]) for r in want_rows), 2)
        if got != want:
            return f"{name}: order_value adds up to {got:.2f}, expected {want:.2f}"

    for name, text in expected.items():
        if (folder / name).read_bytes() != text.encode("utf-8"):
            return f"{name}: the content differs from a fresh run for this student (was it edited?)"
    return None


# ---------------------------------------------------------------------------
# The command line
# ---------------------------------------------------------------------------

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Make the SplitTest data for P8: a checkout experiment (users, assignments, "
                    "orders, events) and a year of shop orders. Synthetic, and the same every "
                    "time for the same student id.",
        epilog="Example: uv run ~/pbi-kit/data/splittest/make_experiment.py --student asha01")
    parser.add_argument("--student", required=True,
                        help="your id: your GitHub username in lower case. The same id always gives the same files.")
    parser.add_argument("--out", default=str(DEFAULT_OUT),
                        help="the folder to write the five CSV files into (made if it is missing). "
                             "Default: ~/pbi-data/splittest")
    parser.add_argument("--check", action="store_true",
                        help="do not write anything: read the files in --out and check their row counts, "
                             "keys and totals against a fresh run. Prints OK or the first problem.")
    parser.add_argument("--users", type=int, default=None,
                        help="how many users reach the checkout (at least 1000). Leave it out for the full "
                             "experiment (between 40000 and 80000, set by your id); a smaller number makes a "
                             "quick practice set that is too small for the real analysis.")
    parser.add_argument("--shop-orders", type=int, default=None,
                        help="how many week-1 shop orders (at least 500). Leave it out for the full year "
                             "(between 12000 and 18000, set by your id).")
    args = parser.parse_args(argv)
    if args.users is not None and args.users < 1000:
        parser.error("--users must be at least 1000")
    if args.shop_orders is not None and args.shop_orders < 500:
        parser.error("--shop-orders must be at least 500")
    return args


def size_text(n_bytes: int) -> str:
    return f"{n_bytes / 1_000_000:.1f} MB" if n_bytes >= 1_000_000 else f"{n_bytes / 1000:.0f} KB"


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    started = time.perf_counter()
    student = normalise_student(args.student)
    folder = Path(args.out).expanduser()
    _, files = build(student, args.users, args.shop_orders)

    if args.check:
        problem = first_problem(folder, files)
        print("OK" if problem is None else f"Problem: {problem}")
        return 0 if problem is None else 1

    folder.mkdir(parents=True, exist_ok=True)
    print(f"SplitTest data for student {student}, written to {folder}")
    for name, text in files.items():
        data = text.encode("utf-8")
        (folder / name).write_bytes(data)  # overwrites only this file
        print(f"  {name:<16} {text.count(chr(10)) - 1:>8,} rows  {size_text(len(data)):>8}")
    problem = first_problem(folder, files)
    print("Check: OK (row counts, keys and totals)" if problem is None else f"Check: problem: {problem}")
    print(f"Took {time.perf_counter() - started:.1f} s")
    return 0 if problem is None else 1


if __name__ == "__main__":
    sys.exit(main())
