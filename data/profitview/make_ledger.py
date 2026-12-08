# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Make the ProfitView finance data: a chart of accounts, cost centres, two
years of general ledger lines and a monthly budget.

The company is made up. It sells online, through marketplaces and in three
shops, keeps its books in rupees, and its financial year runs from April to
March. The data covers two full financial years, April 2024 to March 2026.

Run it from Git Bash:

    uv run ~/pbi-kit/data/profitview/make_ledger.py --student <your-id>

<your-id> is your GitHub username in lower case. The same id always gives
exactly the same files, on any computer, so your mentor can make your data
again and check your numbers. Two different ids give different companies.

Add --monthly for ProfitView part 2 (P12): it also writes the ledger as one
file per month in ledger/, and next month's ledger file and budget file in
next-month/.

README.md in this folder explains every file and column. The script uses only
the Python standard library, so there is nothing to install.
"""

from __future__ import annotations

import argparse
import hashlib
import random
import re
import sys
import time
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# Fixed facts about the company and the files
# ---------------------------------------------------------------------------

FIRST_MONTH = (2024, 4)  # April 2024: the first month of the first financial year
MONTH_COUNT = 24  # two full financial years
START_DATE = date(2024, 4, 1)
CLOSE_DAY = 5  # the finance team closes each month on the 5th of the next month
DEFAULT_OUT = "~/pbi-data/profitview"

HEADERS = {
    "chart_of_accounts.csv": ["account_id", "account_name", "parent_id", "account_type", "sign", "level", "sort_order"],
    "cost_centres.csv": ["cost_centre_id", "cost_centre_name", "cost_centre_group"],
    "gl_lines.csv": ["line_id", "journal_id", "posting_date", "entered_date", "account_id", "cost_centre_id",
                     "amount", "description"],
    "budget.csv": ["month", "account_group_id", "cost_centre_id", "amount"],
}
LEDGER_HEADER = HEADERS["gl_lines.csv"]  # the monthly files use the same columns

# Cost centres: where in the company money is earned or spent.
COST_CENTRES = [
    ("CC110", "Online store", "Sales channel"),
    ("CC120", "City centre shop", "Sales channel"),
    ("CC130", "Mall shop", "Sales channel"),
    ("CC140", "Station shop", "Sales channel"),
    ("CC150", "Marketplaces", "Sales channel"),
    ("CC210", "Warehouse and delivery", "Operations"),
    ("CC220", "Customer service", "Operations"),
    ("CC310", "Marketing", "Central"),
    ("CC320", "Finance and administration", "Central"),
    ("CC330", "Technology", "Central"),
    ("CC340", "People", "Central"),
]
SHOPS = ["CC120", "CC130", "CC140"]
SHOP_NAMES = {"CC120": "City centre shop", "CC130": "Mall shop", "CC140": "Station shop"}
SITES = SHOPS + ["CC210", "CC320"]  # places that pay rent: three shops, the warehouse, the head office
SITE_NAMES = {**SHOP_NAMES, "CC210": "Warehouse", "CC320": "Head office"}

# The chart of accounts as a tree: section -> account group -> accounts.
# Level 1 is the whole P&L; level 2 a section; level 3 an account group;
# level 4 an account. Only level-4 accounts receive ledger lines, and the
# budget is set for level-3 account groups.
# `sign` is how the P&L shows a line: multiply the sum of `amount` by it.
# Every node in a section has the section's sign, so lines add up to their
# group and groups add up to their section.
SECTIONS = [
    ("4000", "Revenue", "Revenue", -1, [
        ("4100", "Product sales", [("4110", "Online sales"), ("4120", "Shop sales"), ("4130", "Marketplace sales")]),
        ("4200", "Returns and discounts", [("4210", "Sales returns online"), ("4220", "Sales returns shops"),
                                           ("4230", "Discounts and promotions"), ("4240", "Loyalty points redeemed")]),
        ("4300", "Other revenue", [("4310", "Delivery charges collected"), ("4320", "Gift card breakage"),
                                   ("4330", "Extended warranty sales"), ("4340", "Gift wrapping")]),
    ]),
    ("5000", "Cost of sales", "COGS", 1, [
        ("5100", "Cost of goods sold", [("5110", "Cost of goods sold online"), ("5120", "Cost of goods sold shops"),
                                        ("5130", "Stock write-offs"), ("5140", "Stock count differences")]),
        ("5200", "Freight and delivery", [("5210", "Inbound freight"), ("5220", "Outbound delivery"),
                                          ("5230", "Packaging materials"), ("5240", "Returns handling")]),
        ("5300", "Payment and marketplace fees", [("5310", "Card fees"), ("5320", "Digital wallet fees"),
                                                  ("5330", "Marketplace commission"), ("5340", "Payment gateway fees")]),
        ("5400", "Supplier rebates", [("5410", "Volume rebates"), ("5420", "Early payment discounts"),
                                      ("5430", "Supplier marketing contributions")]),
    ]),
    ("6000", "Operating expenses", "Opex", 1, [
        ("6100", "Staff costs", [("6110", "Salaries shops"), ("6120", "Salaries online and operations"),
                                 ("6130", "Salaries head office"), ("6140", "Overtime"), ("6150", "Bonuses"),
                                 ("6160", "Staff benefits"), ("6170", "Recruitment"), ("6180", "Training")]),
        ("6200", "Premises", [("6210", "Rent"), ("6220", "Electricity"), ("6230", "Water"),
                              ("6240", "Repairs and maintenance"), ("6250", "Security"), ("6260", "Cleaning")]),
        ("6300", "Marketing", [("6310", "Online advertising"), ("6320", "Social media"), ("6330", "Print and outdoor"),
                               ("6340", "Promotions and events"), ("6350", "Agency fees")]),
        ("6400", "Technology", [("6410", "Software subscriptions"), ("6420", "Cloud hosting"),
                                ("6430", "Telephone and internet"), ("6440", "IT support")]),
        ("6500", "Administration", [("6510", "Office supplies"), ("6520", "Travel"), ("6530", "Insurance"),
                                    ("6540", "Legal fees"), ("6550", "Audit and accounting fees"),
                                    ("6560", "Bank charges"), ("6570", "Postage and courier")]),
        ("6600", "Depreciation", [("6610", "Depreciation shop fittings"), ("6620", "Depreciation IT equipment"),
                                  ("6630", "Depreciation vehicles")]),
    ]),
    ("7000", "Other income and expense", "Other", -1, [
        ("7100", "Finance income", [("7110", "Interest received"), ("7120", "Exchange gains")]),
        ("7200", "Finance costs", [("7210", "Loan interest"), ("7220", "Lease interest"), ("7230", "Exchange losses")]),
        ("7300", "Other gains and losses", [("7310", "Gain or loss on asset disposal"),
                                            ("7320", "Insurance claims received"), ("7330", "Sundry income")]),
    ]),
]

# Accounts that the company might move from one group to another during the
# two years: (account, the group it was in, the group it moves to).
RECLASS_CHOICES = [
    ("6170", "6100", "6500"),
    ("6180", "6100", "6500"),
    ("6250", "6200", "6500"),
    ("6260", "6200", "6500"),
    ("6430", "6400", "6500"),
    ("6520", "6500", "6100"),
]

# Invoices that can arrive late: (account, cost centres it can belong to).
LATE_CHOICES = [
    ("6240", SHOPS),
    ("6540", ["CC320"]),
    ("6350", ["CC310"]),
    ("6440", ["CC330"]),
]

# How busy each calendar month is (1.0 is an average month). The festive
# season in October and November is the peak; February is the quietest.
SEASON = {4: 0.92, 5: 0.95, 6: 0.90, 7: 0.97, 8: 1.00, 9: 1.03, 10: 1.28, 11: 1.32, 12: 1.12, 1: 0.98, 2: 0.82, 3: 0.95}
SHOP_WEEKDAY = [0.85, 0.85, 0.9, 0.95, 1.1, 1.45, 1.35]  # Monday ... Sunday
ONLINE_WEEKDAY = [1.0, 0.97, 0.97, 0.98, 1.0, 1.04, 1.1]
SHOP_HOURS = list(range(10, 22))  # takings are banked every hour from 10:00 to 21:00
SHOP_HOUR_WEIGHT = [0.5, 0.6, 0.8, 0.9, 0.85, 0.8, 0.85, 1.0, 1.2, 1.35, 1.3, 0.85]
ONLINE_HOURS = list(range(24))  # online orders settle every hour
ONLINE_HOUR_WEIGHT = [0.35, 0.2, 0.12, 0.1, 0.1, 0.15, 0.3, 0.6, 0.9, 1.1, 1.2, 1.25,
                      1.3, 1.25, 1.2, 1.2, 1.25, 1.35, 1.5, 1.7, 1.8, 1.6, 1.1, 0.65]
SOFTWARE = ["Accounting software", "Email and office suite", "Point-of-sale software", "Design tools",
            "Customer service software", "Analytics software", "Payroll software", "Security software",
            "Website platform", "Stock control software"]
HEADCOUNT = {"CC120": 22, "CC130": 24, "CC140": 18, "CC110": 14, "CC150": 4, "CC210": 34, "CC220": 18,
             "CC310": 8, "CC320": 10, "CC330": 9, "CC340": 5}
SALARY_RANGE = {"CC120": (24000, 38000), "CC130": (24000, 38000), "CC140": (24000, 38000),
                "CC110": (45000, 90000), "CC150": (40000, 80000), "CC210": (22000, 35000),
                "CC220": (25000, 40000), "CC310": (55000, 120000), "CC320": (50000, 130000),
                "CC330": (60000, 150000), "CC340": (45000, 110000)}


def salary_account(cc: str) -> str:
    """Which salaries account a cost centre's staff are paid from."""
    if cc in SHOPS:
        return "6110"
    if cc in ("CC110", "CC150", "CC210", "CC220"):
        return "6120"
    return "6130"


# ---------------------------------------------------------------------------
# Random numbers that are the same on every computer
# ---------------------------------------------------------------------------

class Dice:
    """Random numbers from a text seed, the same on every computer.

    Only random() is used, because Python promises it gives the same numbers
    for the same seed on every version. The helpers below use plain
    arithmetic (no log, sine or power), so the results do not depend on the
    computer's maths library either.
    """

    def __init__(self, seed_text: str) -> None:
        # hash() changes every time Python starts, so SHA-256 is used instead.
        digest = hashlib.sha256(seed_text.encode("utf-8")).digest()
        self._rng = random.Random(int.from_bytes(digest[:8], "big"))

    def uniform(self, low: float, high: float) -> float:
        """A number between low and high."""
        return low + (high - low) * self._rng.random()

    def number(self, low: int, high: int) -> int:
        """A whole number from low to high, both included."""
        return low + int(self._rng.random() * (high - low + 1))

    def pick(self, items):
        """One item from a list or a tuple."""
        return items[int(self._rng.random() * len(items))]

    def chance(self, probability: float) -> bool:
        """True with the given probability, for example 0.25 for one in four."""
        return self._rng.random() < probability

    def noise(self, spread: float) -> float:
        """A factor near 1, such as 0.93 or 1.08: real amounts wobble.

        The sum of three random numbers has a bell shape, which looks like
        real day-to-day variation. `spread` is about one standard deviation.
        """
        total = self._rng.random() + self._rng.random() + self._rng.random()
        return max(0.2, 1.0 + spread * (total - 1.5) * 2.0)

    def sample(self, items: list, count: int) -> list:
        """`count` different items from a list, in a random order."""
        pool = list(items)
        chosen = []
        for _ in range(min(count, len(pool))):
            chosen.append(pool.pop(int(self._rng.random() * len(pool))))
        return chosen


def seed_text(student: str, *parts: object) -> str:
    """The seed for one stream of random numbers: the student id plus a purpose."""
    return "|".join(["profitview", student, *[str(p) for p in parts]])


# ---------------------------------------------------------------------------
# Months and money
# ---------------------------------------------------------------------------

def month_list(count: int = MONTH_COUNT + 1) -> list[tuple[int, int]]:
    """(year, month) pairs from April 2024; the 25th is next month (April 2026)."""
    year, month = FIRST_MONTH
    months = []
    for _ in range(count):
        months.append((year, month))
        month += 1
        if month == 13:
            year, month = year + 1, 1
    return months


def month_key(year: int, month: int) -> str:
    """A month as text, for example 2025-06."""
    return f"{year:04d}-{month:02d}"


def days_in(year: int, month: int) -> int:
    """How many days a month has."""
    nxt = date(year + (month == 12), month % 12 + 1, 1)
    return (nxt - date(year, month, 1)).days


def fiscal_year(year: int, month: int) -> str:
    """The financial year a month belongs to, for example FY2024-25."""
    start = year if month >= 4 else year - 1
    return f"FY{start}-{(start + 1) % 100:02d}"


def paise(rupees: float) -> int:
    """Rupees (a float) to whole paise. Amounts are kept in paise so totals are exact."""
    return round(rupees * 100)


def money(amount_paise: int) -> str:
    """Paise as rupees text with two decimals, for example -1234.50."""
    sign = "-" if amount_paise < 0 else ""
    whole, part = divmod(abs(amount_paise), 100)
    return f"{sign}{whole}.{part:02d}"


# ---------------------------------------------------------------------------
# The chart of accounts
# ---------------------------------------------------------------------------

@dataclass
class Node:
    """One row of the chart of accounts."""
    account_id: str
    account_name: str
    parent_id: str
    account_type: str
    sign: int
    level: int
    sort_order: int = 0


def build_chart(reclass: tuple[str, str, str] | None) -> list[Node]:
    """The chart of accounts as it stands today, in P&L order.

    If an account was moved to another group, the chart shows it under its
    new group (charts of accounts keep no history), after that group's own
    accounts.
    """
    moved_account, _old_group, new_group = reclass if reclass else (None, None, None)
    moved_node = None
    nodes = [Node("PL", "Profit and loss", "", "", -1, 1)]
    groups: dict[str, list[Node]] = {}
    for section_id, section_name, account_type, sign, group_list in SECTIONS:
        nodes.append(Node(section_id, section_name, "PL", account_type, sign, 2))
        for group_id, group_name, accounts in group_list:
            nodes.append(Node(group_id, group_name, section_id, account_type, sign, 3))
            groups[group_id] = []
            for account_id, account_name in accounts:
                node = Node(account_id, account_name, group_id, account_type, sign, 4)
                if account_id == moved_account:
                    moved_node = node
                    continue
                nodes.append(node)
                groups[group_id].append(node)
    if moved_node:
        # The moved account now sits under its new group: insert it after the
        # group's last account. Both groups are in the same section, so its
        # type and sign stay the same.
        moved_node.parent_id = new_group
        last = groups[new_group][-1]
        nodes.insert(nodes.index(last) + 1, moved_node)
    for order, node in enumerate(nodes, start=1):
        node.sort_order = order
    return nodes


def original_group() -> dict[str, str]:
    """Each account's group before any move: account id -> group id."""
    mapping = {}
    for _sid, _sname, _type, _sign, group_list in SECTIONS:
        for group_id, _gname, accounts in group_list:
            for account_id, _aname in accounts:
                mapping[account_id] = group_id
    return mapping


# ---------------------------------------------------------------------------
# The plan: everything about one student's company, decided up front
# ---------------------------------------------------------------------------

@dataclass
class Plan:
    """The student's company: its size, growth, margins and planted events."""
    student: str
    scale: float
    revenue: float  # yearly sales in rupees at the start, before growth
    share: dict[str, float]  # share of sales per channel: online, shops, marketplace
    shop_share: dict[str, float]  # share of shop sales per shop
    growth: dict[str, float]  # yearly growth per channel
    cogs: dict[str, float]  # cost of goods as a share of sales, per channel
    season: dict[int, float]
    salaries: dict[str, list[int]]  # monthly salary per employee, per cost centre
    budget_factor: dict[tuple[str, str], float]  # (financial year, group) -> how the budget differs
    # Planted events: things finance teams meet in real ledgers. Which account,
    # which months and how big differ from student to student.
    reclass: tuple[str, str, str]  # (account, old group, new group)
    reclass_from: int  # index of the first month in the new group
    late_month: int  # index of the month the late line is dated in
    late_entered_month: int
    late_account: str
    late_cost_centre: str
    late_amount: int  # paise
    reversal_months: list[int]  # months with a journal posted twice and then reversed
    crossing_month: int  # the one whose reversal falls in the next month
    returns_months: list[int]
    returns_factor: float
    rebate_months: list[int]
    rebate_factor: float


def make_plan(student: str, scale: float = 1.0) -> Plan:
    """Decide the student's company from their id."""
    dice = Dice(seed_text(student, "plan"))
    revenue = dice.uniform(72e7, 95e7)  # 72 to 95 crore rupees a year
    online = dice.uniform(0.40, 0.50)
    market = dice.uniform(0.12, 0.18)
    share = {"online": online, "market": market, "shops": 1.0 - online - market}
    weights = {cc: dice.uniform(0.8, 1.2) for cc in SHOPS}
    total = sum(weights.values())
    shop_share = {cc: w / total for cc, w in weights.items()}
    growth = {"online": dice.uniform(0.14, 0.26), "shops": dice.uniform(0.02, 0.07),
              "market": dice.uniform(0.20, 0.38)}
    shift = dice.uniform(-0.015, 0.015)
    cogs = {"online": 0.57 + shift, "shops": 0.54 + shift, "market": 0.60 + shift}
    season = {m: s * dice.uniform(0.97, 1.03) for m, s in SEASON.items()}
    salaries = {cc: [dice.number(*SALARY_RANGE[cc]) for _ in range(HEADCOUNT[cc] + 2)] for cc in HEADCOUNT}

    budget_factor = {}
    for fy in ("FY2024-25", "FY2025-26"):
        sales = dice.uniform(0.99, 1.05)  # sales targets are usually a little hopeful
        ranges = {"4100": (sales, sales), "4200": (0.94, 1.04), "4300": (0.95, 1.05),
                  "5100": (sales - 0.005, sales + 0.005), "5200": (0.95, 1.05),
                  "5300": (sales - 0.01, sales + 0.01),
                  "5400": (0.90, 1.05), "6100": (0.97, 1.02), "6200": (0.98, 1.03), "6300": (0.90, 1.08),
                  "6400": (0.95, 1.06), "6500": (0.92, 1.08), "6600": (0.99, 1.01), "7100": (0.80, 1.20),
                  "7200": (0.95, 1.05), "7300": (0.60, 1.40)}
        for group, (low, high) in ranges.items():
            budget_factor[(fy, group)] = dice.uniform(low, high)

    # Planted: one account moves to another group from some month on.
    reclass = dice.pick(RECLASS_CHOICES)
    reclass_from = dice.number(6, 18)
    # Planted: one invoice dated in a month that had already closed.
    late_month = dice.number(2, 19)
    late_entered_month = late_month + dice.number(2, 3)
    late_account, late_centres = dice.pick(LATE_CHOICES)
    late_cost_centre = dice.pick(late_centres)
    late_amount = paise(revenue / 12 * dice.uniform(0.004, 0.008))
    # Planted: journals posted twice by mistake, each followed by its exact reversal.
    reversal_months = sorted(dice.sample(list(range(23)), dice.number(5, 8)))
    crossing_month = dice.pick(reversal_months)
    # Planted: a run of months with far more online returns than usual.
    start = dice.number(3, 20)
    returns_months = list(range(start, start + dice.number(2, 3)))
    returns_factor = dice.uniform(2.0, 2.8)
    # Planted: a quarter in which a supplier deal brings far bigger rebates.
    start = dice.number(1, 21)
    rebate_months = [start, start + 1, start + 2]
    rebate_factor = dice.uniform(2.5, 3.5)
    return Plan(student, scale, revenue, share, shop_share, growth, cogs, season, salaries, budget_factor,
                reclass, reclass_from, late_month, late_entered_month, late_account, late_cost_centre,
                late_amount, reversal_months, crossing_month, returns_months, returns_factor,
                rebate_months, rebate_factor)


# ---------------------------------------------------------------------------
# Making the ledger, one month at a time
# ---------------------------------------------------------------------------

@dataclass
class Journal:
    """One journal: a set of ledger lines posted together.

    The ledger here holds only the profit-and-loss side of each journal. The
    other side (cash, bank, stock, suppliers) is on the balance sheet, which
    ProfitView does not use, so a journal's lines do not add up to zero.
    """
    posted: date
    entered: date
    kind: str  # sales, invoice, payroll, ... (used to pick the planted journals)
    lines: list[tuple[str, str, int, str]] = field(default_factory=list)  # account, cost centre, paise, description
    seq: int = 0
    journal_id: str = ""
    planted: str = ""  # empty for a normal journal
    reverses: Journal | None = None  # for a reversal: the journal it undoes


class MonthMaker:
    """Makes the normal journals of one month, and adds up what the budget is based on."""

    def __init__(self, plan: Plan, index: int, year: int, month: int) -> None:
        self.plan = plan
        self.index = index
        self.year = year
        self.month = month
        self.key = month_key(year, month)
        self.dice = Dice(seed_text(plan.student, "month", self.key))
        self.journals: list[Journal] = []
        self.base: dict[tuple[str, str], int] = defaultdict(int)  # (account, cost centre) -> paise, for the budget
        self.cogs_total = 0  # this month's cost of goods, which rebates depend on

    # -- helpers ------------------------------------------------------------

    def entered_for(self, posted: date) -> date:
        """When a line was keyed in: the same day or up to three days later, inside the month."""
        last = date(self.year, self.month, days_in(self.year, self.month))
        return min(posted + timedelta(days=self.dice.number(0, 3)), last)

    def journal(self, posted: date, kind: str, entered: date | None = None) -> Journal:
        """Start a new journal."""
        j = Journal(posted, entered or posted, kind)
        self.journals.append(j)
        return j

    def add(self, j: Journal, account: str, cc: str, rupees: float, description: str,
            budget_rupees: float | None = None) -> None:
        """Add one line to a journal. Debits (costs) are positive, credits (income) negative.

        `budget_rupees` is the amount the budget is based on when it differs
        from what was posted (only for the planted months).
        """
        amount = paise(rupees)
        if amount == 0:
            return
        j.lines.append((account, cc, amount, description))
        self.base[(account, cc)] += amount if budget_rupees is None else paise(budget_rupees)
        if account in ("5110", "5120"):
            self.cogs_total += amount

    def trend(self, day: date, channel: str) -> float:
        """Growth since April 2024: a straight-line trend, so a forecast has something to find."""
        years = (day - START_DATE).days / 365.25
        return 1.0 + self.plan.growth[channel] * years

    def batches(self, hours: list[int], weights: list[float]) -> list[tuple[int, float]]:
        """The settlement times in a day and each one's share of the day's sales.

        --scale below 1 makes fewer, bigger batches, so a test run is small
        but the monthly totals stay about the same.
        """
        count = max(1, round(len(hours) * self.plan.scale))
        if count >= len(hours):
            total = sum(weights)
            return [(h, w / total) for h, w in zip(hours, weights)]
        step = len(hours) / count
        return [(hours[int(i * step)], 1.0 / count) for i in range(count)]

    # -- sales --------------------------------------------------------------

    def shop_day(self, day: date) -> None:
        """Each shop banks its takings every hour: sales, cost of goods, fees and extras."""
        plan, dice = self.plan, self.dice
        season = plan.season[self.month]
        sale_month = self.month in (1, 7)  # the January and July sales have bigger discounts
        for cc in SHOPS:
            name = SHOP_NAMES[cc]
            daily = (plan.revenue * plan.share["shops"] * plan.shop_share[cc] / 365 * self.trend(day, "shops")
                     * season * SHOP_WEEKDAY[day.weekday()])
            for hour, weight in self.batches(SHOP_HOURS, SHOP_HOUR_WEIGHT):
                sales = daily * weight * dice.noise(0.18)
                when = f"{hour:02d}:00 {name}"
                j = self.journal(day, "sales")
                self.add(j, "4120", cc, -sales, f"Takings {when}")
                self.add(j, "5120", cc, sales * plan.cogs["shops"] * dice.noise(0.02), f"Cost of goods {when}")
                self.add(j, "5310", cc, sales * 0.70 * 0.018, f"Card fees {when}")
                self.add(j, "5320", cc, sales * 0.30 * 0.003, f"Wallet fees {when}")
                if dice.chance(0.5):
                    rate = 0.06 if sale_month else 0.03
                    self.add(j, "4230", cc, sales * rate * dice.noise(0.2), f"Discounts {when}")
                if dice.chance(0.25):
                    self.add(j, "4240", cc, sales * 0.012 * dice.noise(0.2), f"Loyalty points {when}")
                if dice.chance(0.15):
                    self.add(j, "4330", cc, -sales * 0.03 * dice.noise(0.2), f"Warranty sales {when}")
                if dice.chance(0.4 if self.month in (10, 11, 12) else 0.1):
                    self.add(j, "4340", cc, -sales * 0.008 * dice.noise(0.2), f"Gift wrapping {when}")

    def online_day(self, day: date) -> float:
        """Online orders settle every hour. Returns the day's online sales."""
        plan, dice = self.plan, self.dice
        season = plan.season[self.month]
        sale_month = self.month in (1, 7)
        daily = (plan.revenue * plan.share["online"] / 365 * self.trend(day, "online")
                 * season * ONLINE_WEEKDAY[day.weekday()])
        for hour, weight in self.batches(ONLINE_HOURS, ONLINE_HOUR_WEIGHT):
            sales = daily * weight * dice.noise(0.15)
            when = f"{hour:02d}:00"
            j = self.journal(day, "sales")
            self.add(j, "4110", "CC110", -sales, f"Online orders {when}")
            self.add(j, "5110", "CC110", sales * plan.cogs["online"] * dice.noise(0.02), f"Cost of goods online {when}")
            self.add(j, "5340", "CC110", sales * 0.85 * 0.020, f"Gateway fees {when}")
            self.add(j, "5320", "CC110", sales * 0.15 * 0.005, f"Wallet fees online {when}")
            self.add(j, "4310", "CC110", -sales * 0.025 * dice.noise(0.1), f"Delivery charges {when}")
            self.add(j, "5220", "CC110", sales * 0.06 * dice.noise(0.08), f"Courier {when}")
            if dice.chance(0.5):
                rate = 0.06 if sale_month else 0.03
                self.add(j, "4230", "CC110", sales * rate * dice.noise(0.2), f"Discount codes {when}")
            if dice.chance(0.2):
                self.add(j, "4240", "CC110", sales * 0.01 * dice.noise(0.2), f"Loyalty points online {when}")
            if dice.chance(0.1):
                self.add(j, "4330", "CC110", -sales * 0.02 * dice.noise(0.2), f"Warranty sales online {when}")
        return daily

    def marketplace_day(self, day: date) -> float:
        """Marketplaces pay out twice a day, after their commission. Returns the day's sales."""
        plan, dice = self.plan, self.dice
        daily = (plan.revenue * plan.share["market"] / 365 * self.trend(day, "market")
                 * plan.season[self.month] * ONLINE_WEEKDAY[day.weekday()])
        for hour, weight in self.batches([9, 21], [1.0, 1.0]):
            sales = daily * weight * dice.noise(0.12)
            j = self.journal(day, "sales")
            self.add(j, "4130", "CC150", -sales, f"Marketplace payout {hour:02d}:00")
            self.add(j, "5110", "CC150", sales * plan.cogs["market"] * dice.noise(0.02),
                     f"Cost of goods marketplace {hour:02d}:00")
            self.add(j, "5330", "CC150", sales * 0.16, f"Marketplace commission {hour:02d}:00")
            self.add(j, "5220", "CC150", sales * 0.04 * dice.noise(0.1), f"Marketplace delivery {hour:02d}:00")
        return daily

    def returns_day(self, day: date, online_sales: float, market_sales: float) -> None:
        """Customers send goods back: the sale is undone and most goods go back on the shelf."""
        plan, dice = self.plan, self.dice
        # Planted: in a few months online returns run far above normal.
        factor = plan.returns_factor if self.index in plan.returns_months else 1.0
        for _ in range(3):
            value = online_sales * 0.07 / 3 * dice.noise(0.3)
            j = self.journal(day, "returns")
            self.add(j, "4210", "CC110", value * factor, "Online returns", budget_rupees=value)
            self.add(j, "5110", "CC110", -value * plan.cogs["online"] * 0.8, "Restocked online returns")
            self.add(j, "5240", "CC210", value * 0.08 * dice.noise(0.2), "Returns handling")
        value = market_sales * 0.09 * dice.noise(0.3)
        j = self.journal(day, "returns")
        self.add(j, "4210", "CC150", value, "Marketplace returns")
        self.add(j, "5110", "CC150", -value * plan.cogs["market"] * 0.8, "Restocked marketplace returns")
        for cc in SHOPS:
            shop_daily = (plan.revenue * plan.share["shops"] * plan.shop_share[cc] / 365
                          * self.trend(day, "shops") * plan.season[self.month])
            value = shop_daily * 0.025 * dice.noise(0.35)
            j = self.journal(day, "returns")
            self.add(j, "4220", cc, value, f"Shop returns {SHOP_NAMES[cc]}")
            self.add(j, "5120", cc, -value * plan.cogs["shops"] * 0.85, f"Restocked returns {SHOP_NAMES[cc]}")

    # -- day-to-day costs ---------------------------------------------------

    def daily_costs(self, day: date, sales_today: float) -> None:
        """Costs that come every day: freight in, bank charges, online advertising."""
        dice = self.dice
        for n in range(dice.number(1, 2)):
            j = self.journal(day, "invoice", self.entered_for(day))
            self.add(j, "5210", "CC210", sales_today * 0.012 / 1.5 * dice.noise(0.3), f"Inbound freight {n + 1}")
        j = self.journal(day, "bank")
        self.add(j, "6560", "CC320", self.plan.revenue / 365 * 0.0006 * dice.noise(0.3), "Bank charges")
        ad_weight = 1.3 if self.month in (9, 10, 11) else 1.0
        for platform in ("Search ads", "Display ads"):
            j = self.journal(day, "invoice")
            self.add(j, "6310", "CC310", self.plan.revenue / 365 * 0.012 * ad_weight * dice.noise(0.25), platform)

    def weekly_costs(self, day: date) -> None:
        """Costs that come every Monday."""
        plan, dice = self.plan, self.dice
        weekly = plan.revenue / 52
        j = self.journal(day, "invoice", self.entered_for(day))
        self.add(j, "5230", "CC210", weekly * 0.006 * dice.noise(0.2), "Packaging materials")
        j = self.journal(day, "invoice", self.entered_for(day))
        self.add(j, "6320", "CC310", weekly * 0.004 * dice.noise(0.3), "Social media campaign")
        j = self.journal(day, "invoice", self.entered_for(day))
        self.add(j, "6570", "CC320", weekly * 0.0008 * dice.noise(0.3), "Postage and courier")
        for cc in SHOPS + ["CC210"]:
            j = self.journal(day, "payroll")
            self.add(j, "6140", cc, weekly * 0.0006 * dice.noise(0.4), f"Overtime {SITE_NAMES[cc]}")
            j = self.journal(day, "stock")
            self.add(j, "5130", cc, weekly * 0.0006 * dice.noise(0.5), f"Damaged stock {SITE_NAMES[cc]}")

    # -- monthly costs and income ------------------------------------------

    def day(self, number: int) -> date:
        """A day of this month (a number past the month's end gives the last day)."""
        return date(self.year, self.month, min(number, days_in(self.year, self.month)))

    def payroll(self) -> None:
        """Salaries on the last day of the month, one line per person, plus benefits and bonuses."""
        plan, dice = self.plan, self.dice
        last = self.day(31)
        raise_factor = 1.08 if self.index >= 12 else 1.0  # everyone gets a raise in April 2025
        for cc, people in plan.salaries.items():
            count = HEADCOUNT[cc] + (2 if self.index >= 12 and cc in ("CC110", "CC210") else 0)
            j = self.journal(last, "payroll")
            total = 0.0
            for n, monthly in enumerate(people[:count], start=1):
                pay = monthly * raise_factor
                total += pay
                self.add(j, salary_account(cc), cc, pay, f"Salary {self.key} {cc}-E{n:02d}")
            self.add(j, "6160", cc, total * 0.12 * dice.noise(0.03), f"Staff benefits {self.key}")
            if self.month in (6, 9, 12, 3):
                self.add(j, "6150", cc, total * 0.25 * dice.noise(0.2), f"Quarterly bonus {self.key}")
        for n in range(dice.number(1, 4)):
            day = self.day(dice.number(1, 28))
            j = self.journal(day, "invoice", self.entered_for(day))
            self.add(j, "6170", "CC340", plan.revenue * 0.0012 / 30 * dice.noise(0.5), f"Recruitment agency {n + 1}")
        for n in range(dice.number(1, 3)):
            day = self.day(dice.number(1, 28))
            cc = dice.pick(["CC340", "CC120", "CC130", "CC140", "CC220"])
            j = self.journal(day, "invoice", self.entered_for(day))
            self.add(j, "6180", cc, plan.revenue * 0.0010 / 24 * dice.noise(0.5), f"Training course {n + 1}")

    def premises(self) -> None:
        """Rent, power, water, security and cleaning for every site, and repairs."""
        plan, dice = self.plan, self.dice
        escalation = 1.05 if self.index >= 12 else 1.0  # rents rise 5% in April 2025
        size = {"CC120": 1.0, "CC130": 1.3, "CC140": 0.8, "CC210": 1.6, "CC320": 0.9}
        summer = 1.35 if self.month in (4, 5, 6) else 1.0
        monthly = plan.revenue / 12
        for cc in SITES:
            name = SITE_NAMES[cc]
            for account, share, day_no, spread, label in (
                ("6210", 0.032, 1, 0.0, "Rent"), ("6220", 0.009 * summer, 10, 0.12, "Electricity"),
                ("6230", 0.001, 12, 0.15, "Water"), ("6250", 0.0025, 5, 0.03, "Security"),
                ("6260", 0.0025, 5, 0.05, "Cleaning")):
                posted = self.day(day_no)
                j = self.journal(posted, "invoice", self.entered_for(posted))
                rate = escalation if account == "6210" else 1.0
                amount = monthly * share * size[cc] / sum(size.values()) * rate * dice.noise(spread)
                self.add(j, account, cc, amount, f"{label} {self.key} {name}")
        for n in range(dice.number(4, 8)):
            cc = dice.pick(SITES)
            posted = self.day(dice.number(1, 28))
            j = self.journal(posted, "invoice", self.entered_for(posted))
            self.add(j, "6240", cc, monthly * 0.003 / 6 * dice.noise(0.6), f"Repairs {SITE_NAMES[cc]}")

    def marketing_and_tech(self, online_month: float) -> None:
        """Marketing, software, hosting, phones and IT support."""
        plan, dice = self.plan, self.dice
        monthly = plan.revenue / 12
        festive = self.month in (9, 10)
        if festive or dice.chance(0.4):
            posted = self.day(dice.number(1, 20))
            j = self.journal(posted, "invoice", self.entered_for(posted))
            self.add(j, "6330", "CC310", monthly * (0.008 if festive else 0.004) * dice.noise(0.3), "Print and outdoor")
        for n in range(dice.number(2, 4)):
            cc = dice.pick(["CC310", "CC120", "CC130", "CC140"])
            posted = self.day(dice.number(1, 28))
            j = self.journal(posted, "invoice", self.entered_for(posted))
            self.add(j, "6340", cc, monthly * 0.004 / 3 * dice.noise(0.4), f"Promotion event {n + 1}")
        posted = self.day(3)
        j = self.journal(posted, "invoice", self.entered_for(posted))
        self.add(j, "6350", "CC310", monthly * 0.004 * dice.noise(0.05), f"Agency retainer {self.key}")
        for n, product in enumerate(SOFTWARE):
            posted = self.day(1 + n)
            j = self.journal(posted, "invoice", self.entered_for(posted))
            self.add(j, "6410", "CC330", monthly * 0.006 / len(SOFTWARE) * dice.noise(0.04), f"{product} {self.key}")
        posted = self.day(2)
        j = self.journal(posted, "invoice", self.entered_for(posted))
        self.add(j, "6420", "CC330", online_month * 0.009 * dice.noise(0.05), f"Cloud hosting {self.key}")
        for cc in SITES + ["CC220"]:
            posted = self.day(8)
            j = self.journal(posted, "invoice", self.entered_for(posted))
            self.add(j, "6430", cc, monthly * 0.0022 / 6 * dice.noise(0.08), f"Phone and internet {self.key}")
        posted = self.day(4)
        j = self.journal(posted, "invoice", self.entered_for(posted))
        self.add(j, "6440", "CC330", monthly * 0.0015 * dice.noise(0.05), f"IT support contract {self.key}")
        if dice.chance(0.5):
            posted = self.day(dice.number(1, 28))
            j = self.journal(posted, "invoice", self.entered_for(posted))
            self.add(j, "6440", "CC330", monthly * 0.0008 * dice.noise(0.4), "IT support call-out")

    def administration(self) -> None:
        """Office supplies, travel, insurance, legal and audit fees."""
        plan, dice = self.plan, self.dice
        monthly = plan.revenue / 12
        centres = [cc for cc, _name, _group in COST_CENTRES]
        for n in range(dice.number(10, 20)):
            cc = dice.pick(centres)
            posted = self.day(dice.number(1, 28))
            j = self.journal(posted, "invoice", self.entered_for(posted))
            self.add(j, "6510", cc, monthly * 0.0015 / 15 * dice.noise(0.5), "Office supplies")
        for n in range(dice.number(15, 30)):
            cc = dice.pick(centres)
            posted = self.day(dice.number(1, 28))
            j = self.journal(posted, "expenses", self.entered_for(posted))
            self.add(j, "6520", cc, monthly * 0.004 / 22 * dice.noise(0.6), "Travel claim")
        posted = self.day(1)
        j = self.journal(posted, "invoice", self.entered_for(posted))
        self.add(j, "6530", "CC320", monthly * 0.002, f"Insurance {self.key}")
        if dice.chance(0.4):
            posted = self.day(dice.number(1, 28))
            j = self.journal(posted, "invoice", self.entered_for(posted))
            self.add(j, "6540", "CC320", monthly * 0.002 * dice.noise(0.5), "Legal advice")
        if self.month in (6, 9, 12, 3):
            posted = self.day(20)
            j = self.journal(posted, "invoice", self.entered_for(posted))
            self.add(j, "6550", "CC320", monthly * 0.006 * dice.noise(0.1), f"Audit and accounting {self.key}")

    def month_end(self) -> None:
        """Month-end entries: depreciation, rebates, interest and the odd gain or loss."""
        plan, dice = self.plan, self.dice
        last = self.day(31)
        monthly = plan.revenue / 12
        step = 1.06 if self.index >= 12 else 1.0  # new fittings and equipment from April 2025
        j = self.journal(last, "depreciation")
        for cc in SHOPS:
            self.add(j, "6610", cc, monthly * 0.008 / 3 * step, f"Depreciation {self.key} {SHOP_NAMES[cc]}")
        self.add(j, "6620", "CC330", monthly * 0.003 * step, f"Depreciation {self.key} IT equipment")
        self.add(j, "6630", "CC210", monthly * 0.002 * step, f"Depreciation {self.key} vehicles")
        if self.month in (6, 9, 12, 3):  # quarterly stock count: the shelves never match the system exactly
            j = self.journal(last, "stock")
            for cc in SHOPS + ["CC210"]:
                self.add(j, "5140", cc, monthly * 0.001 * dice.uniform(-1.0, 1.5), f"Stock count {SITE_NAMES[cc]}")
        # Supplier rebates are credits that lower the cost of goods.
        # Planted: in one quarter a new supplier deal pays far bigger rebates.
        rebate = self.cogs_total / 100 * 0.006 * dice.noise(0.1)
        factor = plan.rebate_factor if self.index in plan.rebate_months else 1.0
        j = self.journal(last, "rebate")
        self.add(j, "5410", "CC210", -rebate * factor, f"Volume rebate {self.key}", budget_rupees=-rebate)
        j = self.journal(self.day(25), "rebate", self.day(26))
        self.add(j, "5420", "CC320", -self.cogs_total / 100 * 0.0015 * dice.noise(0.15),
                 f"Early payment discounts {self.key}")
        if dice.chance(0.5):
            j = self.journal(self.day(15), "rebate", self.day(16))
            self.add(j, "5430", "CC310", -monthly * 0.002 * dice.noise(0.4), "Supplier marketing contribution")
        j = self.journal(self.day(28), "income")
        self.add(j, "4320", "CC320", -monthly * 0.0012 * dice.noise(0.3), f"Gift card breakage {self.key}")
        # Finance income and costs.
        j = self.journal(last, "finance")
        self.add(j, "7110", "CC320", -monthly * 0.0012 * dice.noise(0.2), f"Interest received {self.key}")
        self.add(j, "7210", "CC320", monthly * 0.006 * (1.0 - self.index * 0.012), f"Loan interest {self.key}")
        for cc in SITES:
            self.add(j, "7220", cc, monthly * 0.004 / 5, f"Lease interest {self.key} {SITE_NAMES[cc]}")
        if dice.chance(0.3):
            j = self.journal(self.day(dice.number(5, 25)), "finance")
            self.add(j, "7120", "CC320", -monthly * 0.0006 * dice.noise(0.5), "Exchange gain on supplier payment")
        if dice.chance(0.3):
            j = self.journal(self.day(dice.number(5, 25)), "finance")
            self.add(j, "7230", "CC320", monthly * 0.0006 * dice.noise(0.5), "Exchange loss on supplier payment")
        if dice.chance(0.08):
            j = self.journal(self.day(dice.number(5, 25)), "other")
            self.add(j, "7310", "CC320", monthly * 0.001 * dice.uniform(-1.5, 1.0), "Sale of old equipment")
        if dice.chance(0.1):
            j = self.journal(self.day(dice.number(5, 25)), "other")
            self.add(j, "7320", "CC320", -monthly * 0.0015 * dice.noise(0.4), "Insurance claim settled")
        if dice.chance(0.3):
            j = self.journal(self.day(dice.number(5, 25)), "other")
            self.add(j, "7330", "CC320", -monthly * 0.0004 * dice.noise(0.5), "Sundry income")

    def make(self) -> None:
        """Make every normal journal of the month."""
        online_month = 0.0
        for day_no in range(1, days_in(self.year, self.month) + 1):
            day = date(self.year, self.month, day_no)
            self.shop_day(day)
            online = self.online_day(day)
            market = self.marketplace_day(day)
            self.returns_day(day, online, market)
            self.daily_costs(day, online + market)
            if day.weekday() == 0:
                self.weekly_costs(day)
            online_month += online
        self.payroll()
        self.premises()
        self.marketing_and_tech(online_month)
        self.administration()
        self.month_end()


# ---------------------------------------------------------------------------
# The planted journals
# ---------------------------------------------------------------------------

def plant_reversals(plan: Plan, months: list[list[Journal]]) -> None:
    """Planted: an invoice posted twice by mistake, then the copy reversed exactly.

    The copy has the same lines as the original. Its reversal has every
    amount with the opposite sign, so the pair adds up to zero. One pair
    straddles a month end, so it moves money between two months.
    """
    for index in plan.reversal_months:
        dice = Dice(seed_text(plan.student, "reversal", index))
        crossing = index == plan.crossing_month
        last_day = days_in(*month_list()[index])
        candidates = [j for j in months[index] if j.kind == "invoice" and not j.planted
                      and (j.posted.day >= last_day - 3 if crossing else j.posted.day <= last_day - 8)]
        original = dice.pick(candidates)
        copy_day = original.posted + timedelta(days=0 if crossing else dice.number(0, 2))
        copy = Journal(copy_day, copy_day, "invoice", list(original.lines), planted="posted twice")
        months[index].append(copy)
        if crossing:
            year, month = month_list()[index + 1]
            back_day = date(year, month, dice.number(1, 5))
            target = index + 1
        else:
            back_day = copy_day + timedelta(days=dice.number(1, 6))
            target = index
        reversal = Journal(back_day, back_day, "reversal",
                           [(a, cc, -amount, "") for a, cc, amount, _d in copy.lines], planted="reversal")
        reversal.reverses = copy  # its description is filled in once the copy has its journal id
        months[target].append(reversal)


def plant_late_posting(plan: Plan, months: list[list[Journal]]) -> None:
    """Planted: one invoice dated in a month that had already been closed.

    It is keyed in weeks later, so it sits in a later month's file but
    carries the earlier date.
    """
    dice = Dice(seed_text(plan.student, "late"))
    year, month = month_list()[plan.late_month]
    posted = date(year, month, dice.number(5, 25))
    e_year, e_month = month_list()[plan.late_entered_month]
    entered = date(e_year, e_month, dice.number(8, 25))
    labels = {"6240": "Repairs", "6540": "Legal advice", "6350": "Campaign design", "6440": "IT support call-out"}
    label = labels[plan.late_account]
    if plan.late_account == "6240":
        label = f"Repairs {SITE_NAMES[plan.late_cost_centre]}"
    journal = Journal(posted, entered, "invoice",
                      [(plan.late_account, plan.late_cost_centre, plan.late_amount, label)], planted="late")
    months[plan.late_entered_month].append(journal)


# ---------------------------------------------------------------------------
# The whole data set
# ---------------------------------------------------------------------------

@dataclass
class Dataset:
    """Everything the script writes, kept in memory before it is written."""
    plan: Plan
    chart: list[Node]
    lines: list[tuple]  # (line_id, journal_id, posted, entered, account, cost centre, paise, description)
    next_lines: list[tuple]  # next month's lines (April 2026), same shape
    budget: list[tuple[str, str, str, int]]  # month, group, cost centre, paise
    budget_by_account: dict[tuple[int, str, str], float]  # (month index, account, cost centre) -> budget paise
    group_at: dict[tuple[int, str], str]  # (month index, account) -> the group it was in that month
    next_budget: list[tuple[str, str, str, int]] = field(default_factory=list)  # April 2026's budget


def number_journals(journals: list[Journal], first_line: int, first_journal: int) -> list[tuple]:
    """Give journals and lines their ids, in the order they were keyed in."""
    journals.sort(key=lambda j: (j.entered, j.posted, j.seq))
    rows = []
    line_id, journal_no = first_line, first_journal
    for j in journals:
        j.journal_id = f"J{journal_no:07d}"
        journal_no += 1
    for j in journals:
        for account, cc, amount, description in j.lines:
            if j.reverses is not None:
                description = f"Reversal of {j.reverses.journal_id}"
            rows.append((line_id, j.journal_id, j.posted, j.entered, account, cc, amount, description))
            line_id += 1
    return rows


def make_budget(plan: Plan, bases: list[dict], group_at: dict) -> tuple[list[tuple], dict]:
    """The monthly budget by account group and cost centre.

    Finance set it before each year from the expected business, so it misses
    the real ups and downs: it is smoother than the actual months, a little
    hopeful on sales, and rounded to whole thousands of rupees.
    """
    months = month_list(MONTH_COUNT)
    by_account: dict[tuple[int, str, str], float] = {}
    for fy_start in (0, 12):
        fy = fiscal_year(*months[fy_start])
        keys = set()
        for index in range(fy_start, fy_start + 12):
            keys.update(bases[index].keys())
        for account, cc in sorted(keys):
            average = sum(bases[i].get((account, cc), 0) for i in range(fy_start, fy_start + 12)) / 12
            for index in range(fy_start, fy_start + 12):
                dice = Dice(seed_text(plan.student, "budget", index, account, cc))
                group = group_at[(index, account)]
                smooth = 0.75 * bases[index].get((account, cc), 0) + 0.25 * average
                by_account[(index, account, cc)] = (smooth * plan.budget_factor[(fy, group)]
                                                    * dice.uniform(0.98, 1.02))
    totals: dict[tuple[int, str, str], float] = defaultdict(float)
    for (index, account, cc), amount in by_account.items():
        totals[(index, group_at[(index, account)], cc)] += amount
    rows = []
    for (index, group, cc), amount in sorted(totals.items()):
        step = 100_000 if abs(amount) >= 10_000_000 else 10_000  # nearest 1,000 rupees, or 100 for small lines
        rounded = round(amount / step) * step
        if rounded != 0:
            rows.append((month_key(*months[index]), group, cc, rounded))
    return rows, by_account


def make_next_budget(plan: Plan, bases: list[dict], group_at: dict) -> list[tuple]:
    """The budget for next month (April 2026), the first month of the next financial year.

    It is made the same way as budget.csv: smoothed from the month's expected business
    (three parts the month itself, one part the average month of the year before), with
    each group's factor from the year before, a little noise, and the same rounding. So it
    has the same columns, signs and rounding as budget.csv.
    """
    index = MONTH_COUNT
    month = month_key(*month_list()[index])
    last_year = range(MONTH_COUNT - 12, MONTH_COUNT)
    totals: dict[tuple[str, str], float] = defaultdict(float)
    for account, cc in sorted(bases[index].keys()):
        average = sum(bases[i].get((account, cc), 0) for i in last_year) / 12
        dice = Dice(seed_text(plan.student, "budget", index, account, cc))
        group = group_at[(index, account)]
        smooth = 0.75 * bases[index][(account, cc)] + 0.25 * average
        factor = plan.budget_factor[(fiscal_year(*month_list()[MONTH_COUNT - 1]), group)]
        totals[(group, cc)] += smooth * factor * dice.uniform(0.98, 1.02)
    rows = []
    for (group, cc), amount in sorted(totals.items()):
        step = 100_000 if abs(amount) >= 10_000_000 else 10_000  # nearest 1,000 rupees, or 100 for small lines
        rounded = round(amount / step) * step
        if rounded != 0:
            rows.append((month, group, cc, rounded))
    return rows


def build(student: str, scale: float = 1.0, with_next: bool = True) -> Dataset:
    """Make the student's whole data set in memory."""
    plan = make_plan(student, scale)
    months = month_list()
    journals: list[list[Journal]] = []
    bases = []
    count = MONTH_COUNT + (1 if with_next else 0)
    for index in range(count):
        maker = MonthMaker(plan, index, *months[index])
        maker.make()
        for seq, j in enumerate(maker.journals):
            j.seq = seq
        journals.append(maker.journals)
        bases.append(maker.base)
    plant_reversals(plan, journals)
    plant_late_posting(plan, journals)
    for month_journals in journals:
        for seq, j in enumerate(month_journals):
            j.seq = seq

    account_group = original_group()
    group_at = {}
    for index in range(MONTH_COUNT + 1):
        for account, group in account_group.items():
            moved = account == plan.reclass[0] and index >= plan.reclass_from
            group_at[(index, account)] = plan.reclass[2] if moved else group

    all_journals = [j for month_journals in journals[:MONTH_COUNT] for j in month_journals]
    lines = number_journals(all_journals, 1, 1)
    next_lines = []
    if with_next:
        next_lines = number_journals(journals[MONTH_COUNT], len(lines) + 1, len(all_journals) + 1)
    budget, by_account = make_budget(plan, bases[:MONTH_COUNT], group_at)
    next_budget = make_next_budget(plan, bases, group_at) if with_next else []
    return Dataset(plan, build_chart(plan.reclass), lines, next_lines, budget, by_account, group_at,
                   next_budget)


# ---------------------------------------------------------------------------
# Writing and checking the files
# ---------------------------------------------------------------------------

def ledger_text(row: tuple) -> str:
    """One ledger line as CSV text."""
    line_id, journal_id, posted, entered, account, cc, amount, description = row
    return f"{line_id},{journal_id},{posted.isoformat()},{entered.isoformat()},{account},{cc},{money(amount)},{description}"


def file_contents(data: Dataset, monthly: bool) -> dict[str, list[str]]:
    """Every file to write: its path inside the output folder and its lines of text."""
    files: dict[str, list[str]] = {}
    files["chart_of_accounts.csv"] = [
        f"{n.account_id},{n.account_name},{n.parent_id},{n.account_type},{n.sign},{n.level},{n.sort_order}"
        for n in data.chart]
    files["cost_centres.csv"] = [",".join(row) for row in COST_CENTRES]
    files["gl_lines.csv"] = [ledger_text(row) for row in data.lines]
    files["budget.csv"] = [f"{m},{g},{cc},{money(a)}" for m, g, cc, a in data.budget]
    if monthly:
        by_month: dict[str, list[str]] = {month_key(*m): [] for m in month_list(MONTH_COUNT)}
        for row, text in zip(data.lines, files["gl_lines.csv"]):
            by_month[row[3].isoformat()[:7]].append(text)  # by the month the line was keyed in
        for key, rows in by_month.items():
            files[f"ledger/{key}.csv"] = rows
        next_key = month_key(*month_list()[MONTH_COUNT])
        files[f"next-month/{next_key}.csv"] = [ledger_text(row) for row in data.next_lines]
        files[f"next-month/budget-{next_key}.csv"] = [f"{m},{g},{cc},{money(a)}" for m, g, cc, a in data.next_budget]
    for name, rows in files.items():
        for text in rows:
            if '"' in text or text.count(",") != len(header_for(name)) - 1:
                raise ValueError(f"{name}: a value holds a comma or a quote: {text}")
    return files


def header_for(name: str) -> list[str]:
    """The header row of a file."""
    if name.startswith("next-month/budget-"):
        return HEADERS["budget.csv"]  # next month's budget has the same columns as budget.csv
    return HEADERS.get(name, LEDGER_HEADER)


def render(name: str, rows: list[str]) -> str:
    """A whole file as text: the header, the rows, LF line endings."""
    return "\n".join([",".join(header_for(name)), *rows]) + "\n"


def size_text(size: int) -> str:
    """A file size in plain words."""
    if size >= 1_000_000:
        return f"{size / 1_000_000:.1f} MB"
    return f"{size / 1_000:.1f} KB"


def write_files(out: Path, files: dict[str, list[str]]) -> None:
    """Write every file, replacing this script's own files and nothing else."""
    out.mkdir(parents=True, exist_ok=True)
    monthly = [name for name in files if name.startswith("ledger/")]
    for name, rows in files.items():
        path = out / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(name, rows), encoding="utf-8", newline="\n")
        if name.startswith("ledger/"):
            if name == monthly[-1]:  # one line for the whole ledger/ folder
                count = sum(len(files[n]) for n in monthly)
                size = sum((out / n).stat().st_size for n in monthly)
                print(f"Wrote {(out / 'ledger').as_posix()}/: {len(monthly)} monthly files "
                      f"({monthly[0][7:14]} to {monthly[-1][7:14]}), {count:,} rows, {size_text(size)}")
            continue
        print(f"Wrote {path.as_posix()}: {len(rows):,} rows, {size_text(path.stat().st_size)}")


def check_files(out: Path, student: str, scale: float, data: Dataset | None = None) -> str:
    """Re-read the files and check them. Returns "OK" or the first problem, in plain words."""
    if data is None:
        data = build(student, scale)
    monthly = (out / "ledger").is_dir() or (out / "next-month").is_dir()
    expected = file_contents(data, monthly)
    for name, rows in expected.items():
        path = out / name
        if not path.exists():
            return f"{path.as_posix()} is missing: run the script again"
        found = path.read_bytes().decode("utf-8", errors="replace")
        if "\r" in found:
            return f"{name} has Windows (CRLF) line endings: was it saved by another program? Run the script again"
        found_lines = found.split("\n")
        if found_lines and found_lines[-1] == "":
            found_lines.pop()
        if not found_lines or found_lines[0] != ",".join(header_for(name)):
            return f"{name}: the header row is not {','.join(header_for(name))}"
        problem = structure_problem(name, found_lines[1:], data)
        if problem:
            return f"{name}: {problem}"
        if len(found_lines) - 1 != len(rows):
            return (f"{name} has {len(found_lines) - 1:,} rows; student {student} should have {len(rows):,}. "
                    "Was it made with another --student?")
        for number, (want, got) in enumerate(zip(rows, found_lines[1:]), start=2):
            if want != got:
                return (f"{name} line {number} is not what student {student} should have: found {got!r}, "
                        f"expected {want!r}. Were the files made with another --student, or changed and saved "
                        "by another program? Run the script again")
    # Totals: the ledger, and the monthly files together, add up to the right amount.
    want = sum(row[6] for row in data.lines)
    ledger_total = file_total(out / "gl_lines.csv")
    if ledger_total != want:
        return f"gl_lines.csv adds up to {money(ledger_total)}, not {money(want)}"
    if monthly:
        monthly_total = sum(file_total(out / name) for name in expected if name.startswith("ledger/"))
        if monthly_total != want:
            return f"the files in ledger/ add up to {money(monthly_total)}, not {money(want)} like gl_lines.csv"
    return "OK"


def file_total(path: Path) -> int:
    """The sum of the amount column of a ledger file, in paise."""
    rows = path.read_text(encoding="utf-8").splitlines()[1:]
    return sum(int(row.split(",")[6].replace(".", "")) for row in rows)


DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}$")
AMOUNT_RE = re.compile(r"-?\d+\.\d{2}$")


def structure_problem(name: str, rows: list[str], data: Dataset) -> str:
    """Check the keys and formats of one file. Returns "" when they are fine."""
    leaves = {n.account_id for n in data.chart if n.level == 4}
    groups = {n.account_id for n in data.chart if n.level == 3}
    centres = {cc for cc, _n, _g in COST_CENTRES}
    width = len(header_for(name))
    seen = set()
    previous_id = None
    for number, text in enumerate(rows, start=2):
        values = text.split(",")
        if len(values) != width:
            return f"line {number} has {len(values)} values, not {width}"
        if name in ("gl_lines.csv",) or name.startswith(("ledger/", "next-month/20")):
            line_id, _j, posted, entered, account, cc, amount, _d = values
            if not line_id.isdigit() or (previous_id is not None and int(line_id) != previous_id + 1):
                return f"line {number}: line_id {line_id} does not follow {previous_id}"
            previous_id = int(line_id)
            if not DATE_RE.match(posted) or not DATE_RE.match(entered) or entered < posted:
                return f"line {number}: a date is not YYYY-MM-DD, or it was entered before its posting date"
            if account not in leaves:
                return f"line {number}: account {account} is not an account in chart_of_accounts.csv"
            if cc not in centres:
                return f"line {number}: cost centre {cc} is not in cost_centres.csv"
            if not AMOUNT_RE.match(amount):
                return f"line {number}: amount {amount} is not a number with two decimals"
        elif name == "budget.csv" or name.startswith("next-month/budget-"):
            month, group, cc, amount = values
            if group not in groups or cc not in centres or not AMOUNT_RE.match(amount):
                return f"line {number}: {text} has an unknown group or cost centre, or a bad amount"
            if (month, group, cc) in seen:
                return f"line {number}: {month}, {group}, {cc} appears twice"
            seen.add((month, group, cc))
        elif name == "chart_of_accounts.csv":
            account_id, _n, parent, _t, sign, level, _o = values
            if account_id in seen:
                return f"account {account_id} appears twice"
            seen.add(account_id)
            if sign not in ("1", "-1") or level not in ("1", "2", "3", "4"):
                return f"line {number}: sign must be 1 or -1 and level 1 to 4"
            if level != "1" and parent not in seen:
                return f"line {number}: parent {parent} is not listed above account {account_id}"
    return ""


# ---------------------------------------------------------------------------
# The command line
# ---------------------------------------------------------------------------

def clean_student(text: str) -> str:
    """The student id in lower case without spaces; refuse anything that is not a GitHub username."""
    student = text.strip().lower()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,38}", student):
        raise argparse.ArgumentTypeError(
            f"{text!r} does not look like a GitHub username (letters, digits and hyphens)")
    return student


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Read the options."""
    parser = argparse.ArgumentParser(
        prog="make_ledger.py",
        description="Make the ProfitView finance data for one student: chart_of_accounts.csv, cost_centres.csv, "
                    "gl_lines.csv (two financial years of ledger lines, April 2024 to March 2026) and budget.csv.",
        epilog="Example: uv run ~/pbi-kit/data/profitview/make_ledger.py --student asha01 --monthly")
    parser.add_argument("--student", required=True, type=clean_student,
                        help="your GitHub username in lower case. The same username always gives the same files.")
    parser.add_argument("--out", default=DEFAULT_OUT,
                        help=f"the folder to write to (default {DEFAULT_OUT}). It is created if it is missing. "
                             "Running the script again replaces its own files there and nothing else.")
    parser.add_argument("--monthly", action="store_true",
                        help="also write the ledger as one file per month in ledger/ (2024-04.csv to 2026-03.csv) "
                             "and next month's files in next-month/ (2026-04.csv, the ledger, and "
                             "budget-2026-04.csv, its budget), for ProfitView part 2 (P12).")
    parser.add_argument("--check", action="store_true",
                        help="write nothing: re-read the files in --out and check the rows, keys and totals "
                             "against what this --student should have. Prints OK or the first problem.")
    parser.add_argument("--scale", type=float, default=1.0,
                        help="how many sales batches to make, from 0.01 to 1 (default 1). A smaller number makes "
                             "fewer, bigger lines with about the same monthly totals; it is for quick tests. "
                             "Always use 1 for your project.")
    args = parser.parse_args(argv)
    if not 0.01 <= args.scale <= 1.0:
        parser.error("--scale must be between 0.01 and 1")
    return args


def main(argv: list[str] | None = None) -> int:
    """Make the files (or check them) and say what happened."""
    args = parse_args(argv)
    out = Path(args.out).expanduser()
    started = time.perf_counter()
    if args.check:
        result = check_files(out, args.student, args.scale)
        print(result)
        return 0 if result == "OK" else 1

    print(f"Making ProfitView data for student {args.student} in {out.as_posix()} ...")
    data = build(args.student, args.scale, with_next=args.monthly)
    files = file_contents(data, args.monthly)
    write_files(out, files)
    result = check_files(out, args.student, args.scale, data)
    seconds = time.perf_counter() - started
    print(f"Check: {result}")
    print(f"Done in {seconds:.1f} seconds.")
    return 0 if result == "OK" else 1


if __name__ == "__main__":
    sys.exit(main())
