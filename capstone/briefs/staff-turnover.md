# Staff turnover: who is leaving, and what do we fix first?

One of the four capstone briefs. Read the [capstone README](../README.md) first: it explains the six weeks, the nine required parts, the main-number rule and the AI rules. If you did the staff-turnover case study in the Essentials course, choose another brief.

## The stakeholder and the request

Daily Basket is a grocery home-delivery company with about 2,000 staff: a head office and three delivery hubs, Northgate, Riverside and Hillview. Most people work in the warehouses, on the delivery vans or in customer support. The people director sends you this message:

> "We keep losing people, and hiring and training their replacements costs us a fortune. Someone on the board said our turnover is over 40%. I don't even know if that's right. Find out who is leaving and what we should fix first. I present to the board at the end of next month."

- **Stakeholder:** the people director.
- **Users:** the people director, who reports to the board each quarter; the three hub managers, who see their own hub's numbers every month.
- **The decision:** which one or two actions to put to the board (for example in one hub, one team, or the first months of a new job), and how to measure next year whether they worked.
- **The deadline:** the board meeting at the end of next month.

### What the stakeholder did not say

- What "turnover" means: every leaver, or only people who chose to leave; over which period; divided by what.
- How the board got its figure.
- Whether contracts that ended, dismissals and retirements count.
- Which groups matter: hubs, departments, teams, levels or how long people had worked there.

Pinning these down is your discovery interview (CP1 task 8). Ask open questions: your mentor plays the people director and knows more than this message says.

## The data

The company's data is **made by a kit script**. Every person, manager and hub is invented, so the data holds no real personal data, and every student gets a different company. It is shaped like a real HR system's export, problems included.

Run this in Git Bash (about 10 seconds, no internet needed):

```bash
uv run ~/pbi-kit/capstone/briefs/make_staff.py --student <your-id>
uv run ~/pbi-kit/capstone/briefs/make_staff.py --student <your-id> --check
```

`<your-id>` is your GitHub username in lower case. The first command writes seven CSV files into `~/pbi-data/capstone/` and prints their row counts. The second reads them back and prints `OK:` and the row count of `staff.csv`. The same id always gives the same files, on any computer, so your mentor can make your data again. The whole set is about 0.5 MB.

| File | One row is | Columns | Rows (they differ per student) |
|---|---|---|---|
| `staff.csv` | one time a person worked at the company (an employment spell) | `staff_id`, `hire_date`, `leave_date` (empty if still there), `leave_reason` (`Resigned`, `Dismissed`, `Retired`, `End of contract`), `department`, `site`, `job_level` (1 to 3; 3 is a manager), `manager_id` (empty for managers), `contract` (`Permanent`, `Fixed term`), `age_band`, `pay_band` (A to E) | about 4,200 to 5,100 |
| `departments.csv` | a department | `department_id`, `department`, `function` (`Operations` or `Head office`), `replacement_cost` (rupees to hire and train one replacement) | 8 |
| `sites.csv` | a site | `site_id`, `site`, `site_type`, `opened` | 4 |
| `headcount_monthly.csv` | one department at one site in one month, from the HR team's own monthly report | `month_start`, `site`, `department`, `headcount_end` (people employed on the last day of the month), `hires`, `leavers` | 588 |
| `promotions.csv` | a promotion | `staff_id`, `promotion_date`, `from_level`, `to_level` | about 850 to 1,000 |
| `survey.csv` | one person's answers in the yearly staff survey (each October, 2023 to 2025) | `survey_year`, `staff_id`, `engagement`, `manager_support`, `workload`, each from 1 (worst) to 5 (best) | about 4,100 to 4,900 |
| `exit_interviews.csv` | an exit interview with a person who resigned | `staff_id`, `leave_date`, `interview_date`, `main_reason`, `would_recommend` (`Yes`, `No`) | about 950 to 1,200 |

- **Period:** everyone who worked there at any time from 1 January 2023 to 30 June 2026.
- **Headcount rule** (the HR report's rule): a person counts on every day from `hire_date` to `leave_date`, both included.
- `job_level` and `pay_band` are the values on the day of the export; `promotions.csv` holds the history.

### Licence and credit

The script is part of the course kit, under the MIT licence. The data it makes is invented and belongs to no one: you may publish it, your report and your findings. Credit line for your report and README:

```text
Data: invented HR data made with the course kit (capstone/briefs/make_staff.py, --student <your-id>). Daily Basket and every person in it are made up.
```

Say clearly in your report that the company is invented.

### Treat it as if it were real

HR data is personal data in real life. Practise as you would at work (CP1's data ethics card):

- Never show a result for a group of fewer than 10 people. Merge small groups or leave them out, and say so.
- Report on hubs, departments, teams, levels and length of service. Do not name a manager on the report: describe "one team at hub X", and give the detail to the people director only.
- `age_band` is a protected characteristic in many countries' employment law. You may check that your findings are not driven by it, but do not recommend anything based on age.

## Known problems of the data

The export was made by a busy HR team, as real exports are. Find each problem in your profile (CP1 task 10), write it with its count in `DATA.md`, and use them for the `Trap:` lines of your KPI cards. Look at least for:

- dates that cannot be true;
- rows written twice;
- one person on more than one row, and whether that is an error;
- the same department written in different ways;
- leave reasons and survey answers that are missing;
- differences between `staff.csv` and the HR team's `headcount_monthly.csv`, and which one is right.

## Does it answer the question?

Yes. `hire_date` and `leave_date` give the headcount on any day, so you can compute turnover for any period and any group, and split leavers by reason. Tenure (how long a person had worked there when they left), the survey and the exit interviews let you ask why. `replacement_cost` turns leavers into rupees for the board.

## Suggested second check for your main number

Route 2, outside your model: **the HR team's monthly report**, `headcount_monthly.csv`, a total the publisher prints. Compare your average headcount and your leavers for the same 12 months with its `headcount_end` and `leavers`, and explain every difference (the export's problems cause part of them). A hand count of one hub's leavers in one month, in DuckDB on the raw `staff.csv`, is a second route as well. State the tolerance in advance.

## What you must build

| Required part | Staff turnover |
|---|---|
| 1. A question and a named stakeholder | Your question for the people director: turnover defined exactly, for which period and groups |
| 2. Data whose licence allows a paid course, vetted, no real personal data | The kit script, the MIT licence, the profile and the problems above in `DATA.md` |
| 3. A star in SQL Server (or a lakehouse) with a stated grain, reconciled to the source | For example `dw.fact_headcount` (one row per person per month end: a periodic snapshot you build from the spells), `dw.fact_leaver` (one row per spell that ended), `dw.fact_survey` (one row per answer), with conformed `dw.dim_date`, `dw.dim_site`, `dw.dim_department`, a tenure-band dimension and a bus matrix that shows them |
| 4. A Power BI model saved as a project, every measure tested against SQL | Measures such as `Headcount`, `Average Headcount`, `Leavers`, `Voluntary Leavers`, `Turnover %` and `Cost of Turnover`, each with a `.dax` file and its SQL result |
| 5. A Python analysis that says how sure you are | For example an interval for the turnover of each hub, or a test of whether people in their first six months leave faster at one hub than at the others |
| 6. Two extensions with a coding agent | For example a survival curve (the share of a month's new starters still there after 1, 3, 6 and 12 months), or a forecast of next quarter's leavers |
| 7. A report in use | An overview for the people director and a hub page each hub manager can read on a phone, with row-level security so each hub manager sees their own hub, tested with two people |
| 8. The main number checked a second way | The HR team's monthly report, or a hand count of one hub |
| 9. A recommendation | One or two actions for the board, each with the number that would show next year whether it worked, in the two-page report and the talk |

## Out of scope

- Pay rises and pay comparisons with other companies (the data has pay bands, not pay).
- Predicting which person will leave next. The report shows groups, never a named person at risk.
- Hiring: where new staff come from and how long hiring takes.

## On an 8 GB laptop

The files are about 0.5 MB in all. The month-end snapshot fact has about 2,000 people x 42 months, about 85,000 rows. Nothing here strains 8 GB.

## Cost

**₹0.** The script and every tool are free. Publishing uses your Fabric trial, or the Desktop-only route.

## Stretch ideas

1. Build the survival curve by monthly intake (cohort), as you did for customers in P2, and show whether new starters at one hub fall away faster.
2. Link the October survey to leaving in the next 12 months: do low `manager_support` scores come before leaving?
3. Give the board the cost of turnover in rupees per hub and per department, with the saving if the worst group fell to the company's average.

## What the defence must show

1. The question, the people director and the decision at the board meeting; your definition of turnover.
2. The board's "over 40%": how it could have been worked out, and the figure you give instead.
3. One hub's turnover traced from rows in `staff.csv` to the card on your overview page.
4. Your main number proved a second way, against the HR team's report or a hand count, with every difference explained.
5. How sure you are of the difference your recommendation rests on, and what would change your mind.
6. Your one or two actions, and the number that would show next year whether they worked.
