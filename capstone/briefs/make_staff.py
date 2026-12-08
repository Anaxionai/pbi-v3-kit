#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Make the data for the capstone brief "Staff turnover" (capstone/briefs/staff-turnover.md).

Daily Basket is a made-up grocery home-delivery company: a head office and three
delivery hubs. Every person, manager and site in the data is invented, so it holds
no real personal data. It is shaped like a real HR export, with the problems a real
export has, and every student gets a different company.

Run it in Git Bash with your own student id (your GitHub username in lower case):

    uv run ~/pbi-kit/capstone/briefs/make_staff.py --student <your-id>

It writes seven CSV files into ~/pbi-data/capstone/ (change that with --out):

    staff.csv              one row per time a person worked at the company (an employment spell)
    departments.csv        the eight departments, with the cost of replacing one leaver in rupees
    sites.csv              the head office and the three hubs
    headcount_monthly.csv  the HR team's own monthly report: headcount, hires and leavers
    promotions.csv         one row per promotion
    survey.csv             one row per answer to the yearly staff survey (each October)
    exit_interviews.csv    one row per exit interview with a person who resigned

The period is 1 January 2023 to 30 June 2026. The same --student always gives the
same files, on any computer. Check the files with the same command plus --check.
The script uses only the Python standard library: there is nothing to install.
The kit's code is under the MIT licence; the data it makes is invented and yours to publish.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import random
import sys
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# The shape of the company and of the files
# ---------------------------------------------------------------------------

COMPANY = "Daily Basket"
START, END = date(2023, 1, 1), date(2026, 6, 30)
DEFAULT_OUT = Path.home() / "pbi-data" / "capstone"
HEAD_OFFICE_SHARE = 0.10  # share of staff (not managers) who work at the head office

# site_id, site, site_type, opened, share of hub staff
SITES = [
    ("S1", "Head Office", "Head office", date(2014, 3, 1), 0.0),
    ("S2", "Northgate Hub", "Delivery hub", date(2014, 3, 1), 0.40),
    ("S3", "Riverside Hub", "Delivery hub", date(2016, 9, 1), 0.35),
    ("S4", "Hillview Hub", "Delivery hub", date(2019, 5, 1), 0.25),
]
HUBS = [s[1] for s in SITES if s[2] == "Delivery hub"]
HEAD_OFFICE = "Head Office"

# department_id, department, function, share of staff in its function, yearly leaving risk, replacement cost (rupees)
DEPARTMENTS = [
    ("D01", "Warehouse", "Operations", 0.46, 0.22, 45000),
    ("D02", "Delivery", "Operations", 0.33, 0.26, 60000),
    ("D03", "Customer Support", "Operations", 0.21, 0.20, 40000),
    ("D04", "Buying", "Head office", 0.30, 0.10, 120000),
    ("D05", "Technology", "Head office", 0.30, 0.12, 200000),
    ("D06", "Finance", "Head office", 0.15, 0.08, 110000),
    ("D07", "People", "Head office", 0.12, 0.09, 90000),
    ("D08", "Marketing", "Head office", 0.13, 0.11, 100000),
]
OPS = [d for d in DEPARTMENTS if d[2] == "Operations"]
HQ = [d for d in DEPARTMENTS if d[2] == "Head office"]
RISK = {d[1]: d[4] for d in DEPARTMENTS}
AGE_BANDS = [("18-24", 0.22), ("25-34", 0.34), ("35-44", 0.22), ("45-54", 0.14), ("55+", 0.08)]
SPELLINGS = {
    "Customer Support": ["Cust Support", "Customer support", "Customer Support "],
    "Warehouse": ["warehouse", "Warehouse "],
    "Delivery": ["Deliveries"],
}
EXIT_REASONS = ["Pay", "Manager", "Workload", "Career growth", "Shift pattern", "Commute", "Personal", "Other"]
BASE_REASONS = [0.24, 0.07, 0.15, 0.14, 0.06, 0.12, 0.17, 0.05]
TEAM_SIZE = 14  # people per manager

FILES = {
    "staff.csv": ["staff_id", "hire_date", "leave_date", "leave_reason", "department", "site", "job_level",
                  "manager_id", "contract", "age_band", "pay_band"],
    "departments.csv": ["department_id", "department", "function", "replacement_cost"],
    "sites.csv": ["site_id", "site", "site_type", "opened"],
    "headcount_monthly.csv": ["month_start", "site", "department", "headcount_end", "hires", "leavers"],
    "promotions.csv": ["staff_id", "promotion_date", "from_level", "to_level"],
    "survey.csv": ["survey_year", "staff_id", "engagement", "manager_support", "workload"],
    "exit_interviews.csv": ["staff_id", "leave_date", "interview_date", "main_reason", "would_recommend"],
}


def clean_id(student: str) -> str:
    """Student ids ignore case and spaces at either end."""
    return student.strip().lower()


def seed_for(student: str) -> int:
    key = "pbi-v3/capstone/staff/" + clean_id(student)
    return int.from_bytes(hashlib.sha256(key.encode("utf-8")).digest()[:8], "big")


def pick(rng: random.Random, weighted):
    return rng.choices([w[0] for w in weighted], weights=[w[1] for w in weighted])[0]


def random_day(rng: random.Random, first: date, last: date) -> date:
    return first + timedelta(days=rng.randint(0, (last - first).days))


def next_month(day: date) -> date:
    return (day.replace(day=28) + timedelta(days=4)).replace(day=1)


def months() -> list[date]:
    found, day = [], START
    while day <= END:
        found.append(day)
        day = next_month(day)
    return found


# ---------------------------------------------------------------------------
# The hidden story and the simulation
# ---------------------------------------------------------------------------

@dataclass
class Spell:
    staff_id: str
    hire: date
    department: str
    site: str
    level: int
    manager: str
    contract: str
    age_band: str
    pay_band: str
    leave: date | None = None
    reason: str = ""
    last_up: date | None = None
    cause: str = ""  # why the simulation made this person leave (used for exit interviews only)


@dataclass
class Story:
    """What is planted for one student. The mentor key prints it; the brief never does."""
    staff_at_start: int
    hot_site: str
    shift_change: date
    hot_manager_department: str
    manager_site: str
    hot_manager: str = ""
    extras: dict = field(default_factory=dict)


def make_story(rng: random.Random) -> Story:
    hot_site = rng.choice(HUBS)
    change_months = [m for m in months() if date(2024, 10, 1) <= m <= date(2025, 6, 1)]
    return Story(
        staff_at_start=rng.randint(1700, 2100),
        hot_site=hot_site,
        shift_change=rng.choice(change_months),
        hot_manager_department=rng.choice(["Customer Support", "Warehouse"]),
        manager_site=rng.choice([h for h in HUBS if h != hot_site]),
    )


def simulate(rng: random.Random, story: Story):
    spells: list[Spell] = []
    promotions: list[dict] = []
    managers: dict[tuple[str, str], list[str]] = {}
    counter = [10001]

    def new_id() -> str:
        value = f"E{counter[0]}"
        counter[0] += rng.randint(1, 4)
        return value

    def person(hire: date, dept: str, site: str, level: int, manager: str) -> Spell:
        contract = "Fixed term" if dept in ("Warehouse", "Delivery") and level == 1 and rng.random() < 0.18 else "Permanent"
        return Spell(staff_id=new_id(), hire=hire, department=dept, site=site, level=level, manager=manager,
                     contract=contract, age_band=pick(rng, AGE_BANDS),
                     pay_band="ABCDE"[min(4, level - 1 + (rng.random() < 0.3))])

    # Managers first (level 3): one per team of about 14 people. Managers stay for the whole period.
    for _, dept, function, share, _, _ in DEPARTMENTS:
        sites = [HEAD_OFFICE] if function == "Head office" else HUBS
        for site in sites:
            if function == "Head office":
                expected = story.staff_at_start * HEAD_OFFICE_SHARE * share
            else:
                site_share = next(s[4] for s in SITES if s[1] == site)
                expected = story.staff_at_start * (1 - HEAD_OFFICE_SHARE) * site_share * share
            for _ in range(max(1, round(expected / TEAM_SIZE))):
                m = person(random_day(rng, date(2012, 1, 1), date(2022, 6, 30)), dept, site, 3, "")
                m.contract = "Permanent"
                spells.append(m)
                managers.setdefault((dept, site), []).append(m.staff_id)
    story.hot_manager = rng.choice(managers[(story.hot_manager_department, story.manager_site)])

    def place(hire: date) -> Spell:
        if rng.random() < HEAD_OFFICE_SHARE:
            dept, site = pick(rng, [(d[1], d[3]) for d in HQ]), HEAD_OFFICE
        else:
            dept = pick(rng, [(d[1], d[3]) for d in OPS])
            site = pick(rng, [(s[1], s[4]) for s in SITES if s[4] > 0])
        manager = rng.choice(managers[(dept, site)])
        if (dept, site) == (story.hot_manager_department, story.manager_site) and rng.random() < 0.35:
            manager = story.hot_manager
        return person(hire, dept, site, 1 if rng.random() < 0.8 else 2, manager)

    active = [place(random_day(rng, date(2015, 1, 1), date(2022, 12, 31))) for _ in range(story.staff_at_start)]
    spells.extend(active)
    rehires: list[tuple[date, Spell]] = []
    for month in months():
        month_end = next_month(month) - timedelta(days=1)
        leavers = 0
        for p in list(active):
            tenure = (month - p.hire).days / 365
            monthly = RISK[p.department] / 12
            cause = ""
            if tenure < 1:
                if p.site == story.hot_site and p.hire >= story.shift_change:
                    monthly *= 5.0 if tenure < 0.5 else 2.5
                    cause = "shift"
                else:
                    monthly *= 1.8
            if p.manager == story.hot_manager:
                monthly *= 2.4
                cause = "manager"
            if (month - (p.last_up or p.hire)).days > 3 * 365 and p.level < 3:
                monthly *= 1.5
                cause = cause or "stuck"
            if p.contract == "Fixed term" and tenure >= 1 and rng.random() < 0.25:
                p.leave, p.reason, p.cause = random_day(rng, month, month_end), "End of contract", "contract"
            elif rng.random() < monthly:
                p.leave = random_day(rng, month, month_end)
                if p.age_band == "55+" and rng.random() < 0.3:
                    p.reason = "Retired"
                elif rng.random() < 0.1:
                    p.reason = "Dismissed"
                else:
                    p.reason = "Resigned"
                p.cause = cause
                if p.reason == "Resigned" and rng.random() < 0.012:
                    back = p.leave + timedelta(days=rng.randint(60, 300))
                    if back <= END:
                        rehires.append((back, p))
            elif rng.random() < 0.012 and p.level < 3:
                when = random_day(rng, month, month_end)
                promotions.append({"staff_id": p.staff_id, "promotion_date": when, "from_level": p.level,
                                   "to_level": p.level + 1})
                p.last_up = when
                p.level += 1
                p.pay_band = "ABCDE"[min(4, p.level)]
            if p.leave:
                active.remove(p)
                leavers += 1
        # People rehired this month come back under their old staff_id: a second row in staff.csv.
        for back, old in [r for r in rehires if month <= r[0] <= month_end]:
            again = Spell(staff_id=old.staff_id, hire=back, department=old.department, site=old.site,
                          level=old.level, manager=old.manager, contract="Permanent", age_band=old.age_band,
                          pay_band=old.pay_band, last_up=back)
            spells.append(again)
            active.append(again)
        growth = 1.004 if month < date(2025, 1, 1) else 1.0
        for _ in range(max(0, round(leavers * growth + rng.gauss(3, 3)))):
            p = place(random_day(rng, month, month_end))
            spells.append(p)
            active.append(p)
    story.extras["rehires"] = sum(1 for back, _ in rehires if back <= END)
    return spells, promotions


def exit_interviews(rng: random.Random, spells: list[Spell]) -> list[dict]:
    rows = []
    for p in spells:
        if p.reason != "Resigned" or rng.random() > 0.55:
            continue
        weights = list(BASE_REASONS)
        if p.cause == "manager":
            weights[EXIT_REASONS.index("Manager")] += 0.9
        elif p.cause == "shift":
            weights[EXIT_REASONS.index("Shift pattern")] += 0.7
        elif p.cause == "stuck":
            weights[EXIT_REASONS.index("Career growth")] += 0.5
        reason = rng.choices(EXIT_REASONS, weights=weights)[0]
        interview = max(p.hire, p.leave - timedelta(days=rng.randint(0, 7)))
        recommend = "Yes" if rng.random() < (0.25 if reason in ("Manager", "Shift pattern") else 0.55) else "No"
        rows.append({"staff_id": p.staff_id, "leave_date": p.leave, "interview_date": interview,
                     "main_reason": reason, "would_recommend": recommend})
    return rows


def survey_rows(rng: random.Random, spells: list[Spell], story: Story) -> list[dict]:
    rows = []
    for year in (2023, 2024, 2025):
        day = date(year, 10, 15)
        for p in spells:
            if p.hire > day or (p.leave and p.leave < day) or rng.random() > 0.7:
                continue
            soon = p.leave is not None and (p.leave - day).days < 300
            workload = min(5, max(1, round(rng.gauss(3.0 - (0.7 if soon else 0), 0.9))))
            support = min(5, max(1, round(rng.gauss(2.2 if p.manager == story.hot_manager else 3.4, 0.8))))
            engage = min(5, max(1, round(rng.gauss(3.5 - (0.5 if soon else 0), 0.9))))
            rows.append({"survey_year": year, "staff_id": p.staff_id, "engagement": engage,
                         "manager_support": support, "workload": workload})
    return rows


def headcount_report(spells: list[Spell]) -> list[dict]:
    """The HR team's monthly report, made from the true dates before the export's problems.

    A person counts on every day from hire_date to leave_date, both included.
    """
    teams = sorted({(p.site, p.department) for p in spells}, key=lambda t: ([s[1] for s in SITES].index(t[0]), t[1]))
    rows = []
    for month in months():
        month_end = next_month(month) - timedelta(days=1)
        for site, dept in teams:
            team = [p for p in spells if p.site == site and p.department == dept]
            rows.append({
                "month_start": month, "site": site, "department": dept,
                "headcount_end": sum(1 for p in team if p.hire <= month_end and (p.leave is None or p.leave >= month_end)),
                "hires": sum(1 for p in team if month <= p.hire <= month_end),
                "leavers": sum(1 for p in team if p.leave and month <= p.leave <= month_end),
            })
    return rows


def generate(student: str) -> tuple[dict[str, list[dict]], Story]:
    """Every file's rows for one student, and the planted story (for the mentor key)."""
    rng = random.Random(seed_for(student))
    story = make_story(rng)
    spells, promotions = simulate(rng, story)
    report = headcount_report(spells)
    exits = exit_interviews(rng, spells)
    survey = survey_rows(rng, spells, story)

    # The problems a real export has. The HR report above was made before them.
    staff = [{"staff_id": p.staff_id, "hire_date": p.hire, "leave_date": p.leave, "leave_reason": p.reason,
              "department": p.department, "site": p.site, "job_level": p.level, "manager_id": p.manager,
              "contract": p.contract, "age_band": p.age_band, "pay_band": p.pay_band} for p in spells]
    leavers = [row for row in staff if row["leave_date"]]
    blank = rng.sample(leavers, k=len(leavers) // 40)
    for row in blank:
        row["leave_reason"] = ""  # reason not recorded
    impossible = rng.sample([r for r in leavers if r not in blank], k=6)
    for row in impossible:
        row["leave_date"] = row["hire_date"] - timedelta(days=rng.randint(1, 30))  # keyed in wrong
    respelt = 0
    for row in rng.sample(staff, k=len(staff) // 60):
        if row["department"] in SPELLINGS:
            row["department"] = rng.choice(SPELLINGS[row["department"]])
            respelt += 1
    doubled = [dict(row) for row in rng.sample(staff, k=5)]  # the export wrote these rows twice
    staff.extend(doubled)
    for row in rng.sample(survey, k=len(survey) // 100):
        row["workload"] = ""  # question skipped
    staff.sort(key=lambda r: (r["staff_id"], r["hire_date"]))
    promotions.sort(key=lambda r: (r["promotion_date"], r["staff_id"]))
    exits.sort(key=lambda r: (r["leave_date"], r["staff_id"]))
    story.extras.update({"blank_reasons": len(blank), "leave_before_hire": [r["staff_id"] for r in impossible],
                         "respelt": respelt, "doubled": [r["staff_id"] for r in doubled]})
    tables = {
        "staff.csv": staff,
        "departments.csv": [{"department_id": d[0], "department": d[1], "function": d[2], "replacement_cost": d[5]}
                            for d in DEPARTMENTS],
        "sites.csv": [{"site_id": s[0], "site": s[1], "site_type": s[2], "opened": s[3]} for s in SITES],
        "headcount_monthly.csv": report,
        "promotions.csv": promotions,
        "survey.csv": survey,
        "exit_interviews.csv": exits,
    }
    return tables, story


# ---------------------------------------------------------------------------
# Writing and checking the files
# ---------------------------------------------------------------------------

def to_csv_text(name: str, rows: list[dict]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FILES[name], lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({k: (v.isoformat() if isinstance(v, date) else ("" if v is None else v)) for k, v in row.items()})
    return buffer.getvalue()


def write_files(tables: dict[str, list[dict]], out: Path) -> list[tuple[str, int, int]]:
    out.mkdir(parents=True, exist_ok=True)
    written = []
    for name, rows in tables.items():
        data = to_csv_text(name, rows).encode("utf-8")
        (out / name).write_bytes(data)
        written.append((name, len(rows), len(data)))
    return written


def first_problem(student: str, out: Path) -> str | None:
    """Check the files in `out` against what this student id gives. None when all is well."""
    expected, _ = generate(student)
    for name, header in FILES.items():
        path = out / name
        if not path.exists():
            return f"{path} is missing: run the script without --check first"
        raw = path.read_bytes()
        if b"\r\n" in raw[:4096]:
            return f"{name} has Windows line endings: was it saved again from Excel? Make it again."
        with path.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.reader(handle))
        if not rows or rows[0] != header:
            return f"{name}: the header should be {','.join(header)}"
        if raw.decode("utf-8") != to_csv_text(name, expected[name]):
            return (f"{name} has {len(rows) - 1:,} rows but differs from what --student {clean_id(student)} gives "
                    f"({len(expected[name]):,} rows): were the files made for another student id, or edited?")
    return None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=f"Make the Staff turnover capstone data: {COMPANY}, an invented grocery home-delivery company, "
                    "January 2023 to June 2026. Writes seven CSV files. No row belongs to a real person.",
        epilog="Example: uv run ~/pbi-kit/capstone/briefs/make_staff.py --student asha01")
    parser.add_argument("--student", required=True,
                        help="your student id: your GitHub username in lower case. The same id always gives the same files.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT,
                        help="the folder to write into (made if it is missing). Default: ~/pbi-data/capstone")
    parser.add_argument("--check", action="store_true",
                        help="do not write anything: read the files in --out again and check them against your "
                             "student id. Prints OK or the first problem.")
    return parser


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = build_parser()
    args = parser.parse_args(argv)
    student = clean_id(args.student)
    if not student:
        parser.error("--student needs your id, for example --student asha01")
    out = args.out.expanduser()
    if args.check:
        problem = first_problem(student, out)
        if problem:
            print(f"Problem: {problem}")
            return 1
        staff = len(generate(student)[0]["staff.csv"])
        print(f"OK: 7 files in {out.as_posix()} match student {student} ({staff:,} rows in staff.csv)")
        return 0
    tables, _ = generate(student)
    print(f"{COMPANY} staff data for student {student}. Invented: no row belongs to a real person.")
    written = write_files(tables, out)
    for name, rows, size in written:
        print(f"  {name:<22} {rows:>7,} rows {size / 1000:>8.1f} KB")
    print(f"Wrote 7 files to {out.as_posix()}. Check them with the same command plus --check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
