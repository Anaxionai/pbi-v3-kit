# Your personal capstone

In the last six weeks of the course you answer one business question for one stakeholder, from data you may use, with everything the course taught you: a star in SQL Server, a Power BI model whose every measure is proved against SQL, a Python analysis that says how sure you are, a report people have tested, and a recommendation you defend. You plan it in week 23, and your mentor approves the plan. Your own tasks for weeks 24 to 28 are then created from that plan.

## The six weeks

| Week | Module | What happens |
|---|---|---|
| 23 | CP1: business case and plan | Five learn cards and a concept check, then your plan, one part per task: the business case, a discovery interview with your mentor as the stakeholder, the metric tree, the data and its licence, the star, the report pages and the milestones. A plan review with your mentor on Friday. |
| 24 | CP2: data, model and analysis (milestone M1) | Your own tasks, about 17 hours: load and clean the data safe to re-run, the star and its reconciliation, the model and the base measures, each tested against SQL. Friday demo. |
| 25 | CP2 (milestone M2) | Your own tasks, about 10 hours: the other KPIs, how sure you are (an interval or a test), the report pages and the main number's second check. Then "Fix the review findings" (3 hours) and the Friday demos task (2 hours). |
| 26 | CP3: extend, publish and test (milestone M3) | Five course tasks (coding agents, reviewing work, case interviews, a concept check, five practice cases), then your own tasks, about 12 hours: two extensions built **with a coding agent**, reviewed and tested. |
| 27 | CP3 (milestone M4) | Two course tasks (portfolio card, GitHub profile), then your own tasks, about 13 hours: security if audiences differ, publishing while your Fabric trial runs or the Desktop-only route, performance, a usability test with two people, accessibility and the phone layout, a data dictionary. A demo and mentor review (1 hour). |
| 28 | CP4: present, defend, get hired (milestone M5) | Eight course tasks (data story, interviews, concept check, CV, timed SQL and Excel tests, two mock interviews), then your own tasks, about 7 hours: the two-page report, the deck and talk, the portfolio page. The final defence (gate G9) ends the course. |

The milestone hours (about 17, 10, 12, 13 and 7) leave room for each week's course tasks, demos, the SQL drill and the mock interviews. No week is over 22 hours.

## Step 1: choose a brief, or pitch your own case

Read the four briefs in [`briefs/`](briefs/README.md) and choose one:

| Brief | The stakeholder's request | Data |
|---|---|---|
| [Bike share](briefs/bike-share.md) | "Bikes are never where people want them in the morning. Where should the vans go?" | Real: London's cycle hire journeys, Transport for London |
| [Flight delays](briefs/flight-delays.md) | "Customers say we are always late. Which routes and causes should we fix first?" | Real: US airline on-time records, Bureau of Transportation Statistics |
| [Hotel cancellations](briefs/hotel-cancellations.md) | "Too many bookings are cancelled. Should we change the deposit rules?" | Real: bookings of two hotels, published with a journal article |
| [Staff turnover](briefs/staff-turnover.md) | "We keep losing people. Who is leaving and what do we fix first?" | Made by a kit script, different for every student |

If you did the staff-turnover case study in the Essentials course, choose another brief.

### Your own case: the tests

You may pitch your own case instead, if it passes **all** of these tests. Check them before CP1 task 7, and show your `## Business case` to your mentor on that day.

1. **The licence allows use in a paid course**, quoted from the publisher's own page: for example CC0, CC BY 4.0, ODC-By, ODbL or the UK Open Government Licence. A "non-commercial" (NC) licence fails. "All rights reserved" fails. A copy of someone else's data on another website (a re-upload) fails unless the original publisher's licence allows it.
2. **No real personal data**: no names, emails, phone numbers, exact addresses or free-text notes about people. Data about people is fine when it is grouped or made up.
3. **You can reach it without a sign-in** that other people cannot get: a direct download or a documented API.
4. **About 1 GB or less**, so it loads on an 8 GB laptop.
5. **A decision a real manager could take** with your answer. It has a measure, a time range and at least one way to compare groups.

Before you pitch, run `curl -s -o /dev/null -w "%{http_code} %{size_download}\n" "<data address>"`. You should see `200` and a size in bytes. If your case fails a test, choose a kit brief: six weeks are too short to fight the data's terms.

## Step 2: fill in your plan

In CP1 task 7, copy [`plan-template/PLAN.md`](plan-template/PLAN.md) to `capstone/PLAN.md` in your task folder. Each later CP1 task copies your `capstone/` folder forward with `cp -r ../<that folder>/capstone .` and fills the next part:

| CP1 task | What it fills |
|---|---|
| 7. Pitch your own business case or choose a kit brief | The top lines, `## Business case` with `### Not in this capstone`, the draft `## Question`, and "What delivers it" in `## Required parts` |
| 8. Run the discovery interview with your mentor as stakeholder; write requirements | `capstone/discovery.md`, `## Stakeholder and requirements` (`### Users`, `### Requirements`, `### Open questions`), and the rewritten `## Question` |
| 9. Draw the metric tree and write the KPI definition cards | `## Metric tree`, `## KPI cards`, `## Main number` with `### Second check` and `### How it could be wrong` |
| 10. Get and vet the data | `capstone/DATA.md`, `capstone/sample/`, the profile in `evidence.md`, and `## Data and licence` |
| 11. Design the star | `## The star` (`### Grain`, `### Bus matrix`, `### Diagram`, `### Measures`, `### Where it is built`) |
| 12. Wireframe the report pages | `## Report pages`, one `### Page: <name>` each, and `### Left out` |
| 13. Split the work into milestones and submit the plan | `## Milestones` (`### Backlog`, `### M1 (week 24)` to `### M5 (week 28)`), `## Risks` with its two sub-headings, and the Milestone column of `## Required parts` |
| 14. Plan review with your mentor | `capstone/PLAN-REVIEW.md`, `capstone/PROGRESS.md` (`## Week 23`), `EXPLAIN.md`, and the changes the review asks for |

Keep every heading of `PLAN.md` exactly as it is. The script that creates your tasks finds each part by its heading.

## The nine required parts

Every approved plan has all nine, each with at least one Must item in the backlog:

| Part | Where you learnt it |
|---|---|
| 1. A question and a named stakeholder | CP1; the map (MAP) |
| 2. Data whose licence allows a paid course, vetted, no real personal data | Launchpad, MAP, CP1 |
| 3. A star in SQL Server (or a lakehouse) with a stated grain, reconciled to the source | ShopQuery (P3), ProfitView (P9, P12) |
| 4. A Power BI model saved as a project, every measure tested against SQL in DAX query view | SalesBoard (P4, P5) |
| 5. A Python analysis that says how sure you are (an interval or a test) | MatchStats (P7), SplitTest (P8), ChurnWatch (P10) |
| 6. Two extensions built with a coding agent in CP3, reviewed and logged | CP3 |
| 7. A report in use: two-user usability test, accessibility, phone layout, published while the trial runs or the Desktop-only route | SalesBoard (P6, P11) |
| 8. The main number checked a second way | every project |
| 9. A recommendation: the two-page report, the talk and the defence | CP4 |

Reuse your own work from the course projects: it is your parts bin. Copying another student's work is not reuse.

### The main-number rule

Your main number (the KPI under `## Main number`) is proved by **two routes**:

1. your DAX measure, run in DAX query view; and
2. a route **outside your model**: DuckDB or pandas on the raw files, a total the publisher prints, or a hand count on one small slice.

You state the tolerance in advance (for example "equal", or "within 0.5%"). SQL on your own star does **not** count as the second route: it is how you prove every other measure (required part 4). A generated M2 task does the second check, and the result goes into `evidence.md`.

## Step 3: the plan review

On Friday of week 23 you walk your mentor through `PLAN.md` in 5 minutes. Find the session on Calendar and answer Going. Your mentor gives numbered notes and checks, among other things, that:

- every milestone fits its hours, and each one ends with something checkable;
- all nine required parts are there, each with a Must item;
- the data's licence allows a paid course, and you quoted it;
- you have an 8 GB route, and a Desktop-only route for publishing;
- every proof you plan is text that AxReview can read.

Write every note in `capstone/PLAN-REVIEW.md`, change the plan, raise `Plan version` by one and record the outcome: approved, or sent back with the date of a second review (by Monday of week 24 at the latest).

## Step 4: your own tasks are created from the approved plan

After approval, your tasks for weeks 24 to 28 are created from the `capstone/PLAN.md` **in the folder of CP1 task 14**, the plan review. Keep the plan up to date there until your mentor approves it.

- Each backlog item of 1 to 3 hours becomes one task, or two small items of the same part become one task. If your plan names an idea the course never taught, a 1-hour learn card comes before the task that needs it.
- Four tasks are added for everyone: "Fix the review findings" (week 25, 3 hours), "Friday demos to your mentor, weeks 24 and 25" (week 25, 2 hours), "Demo and mentor review" (week 27, 1 hour) and "Final defence: present, answer questions and share your record" (week 28, 3 hours).
- Each task has a brief and a What AxReview checks list, like every other task in the course.
- For now, staff create your tasks with a script, until the portal does it itself. The portal sends you one notification and one email for each task: about 27 at once (your own tasks plus the staff items). Your mentor tells you before it happens.

## Your board

Your own tasks appear under Module, **after each module's course tasks**. Each one says Assigned to you, and its title starts with its week: `Week 24: ...` to `Week 28: ...`.

**Board order is not week order.** Read the board with this table:

| Module on the board | In this order | When you do them |
|---|---|---|
| CP2 | Course task 1, "How your capstone tasks work: the board, reviews and re-planning" | Monday of week 24, first |
| | Your `Week 24: ...` tasks, then your `Week 25: ...` tasks | In board order |
| | "Fix the review findings", then "Friday demos to your mentor, weeks 24 and 25" | End of week 25 |
| CP3 | Course tasks 1 to 5 (agent, review and case-interview cards, the concept check, five practice cases) | Week 26, before your own week 26 tasks |
| | Course tasks 6 and 7 (portfolio card, GitHub profile) | Week 27 |
| | Your `Week 26: ...` tasks, then your `Week 27: ...` tasks, then "Demo and mentor review" | In board order |
| CP4 | Course tasks 1 to 8 (data story and interview cards, concept check, CV, timed tests, mock interviews) | Week 28: the timed tests on Monday, the mock interviews on Tuesday or Wednesday |
| | Your `Week 28: ...` tasks | Week 28, before the defence |
| | "Final defence: present, answer questions and share your record" | Thursday or Friday of week 28, the last task of the course |

## How your tasks are reviewed

- **AxReview reads only the files committed in that task's folder. It never opens Power BI or Excel and never runs your SQL or Python.** So the proof is text: row counts, query results, DAX query view results and test output, pasted into `evidence.md` in the task folder under a `##` heading per item. A screenshot is welcome for people, but it never counts as proof.
- **Read What AxReview checks before you build.** Under Files to hand in are the files AxReview opens. Under Needed to pass are the checks; at least one usually needs pasted output.
- **Every measure has its text evidence**: the measure in a `.dax` file (`DEFINE MEASURE` with an `EVALUATE` that shows it), the query's M in a `.pq` file, the model in `model.md`, the report in `report.md`. AxReview cannot read the Power BI project files yet, so a must-hit never rests on them.
- **Fix Changes requested before you go on.** Later tasks copy that task's `capstone/` folder, so a fault you leave travels with it.

### The copy-forward of `capstone/`

Your product lives in a `capstone/` folder inside each task folder. Each own task starts by copying it forward and names the task to copy from:

- the first CP2 task copies it from the folder of CP1 task 14, the plan review, where your approved `PLAN.md` and `PROGRESS.md` are;
- each later task copies it from the task before it.

From week 24 the folder holds a Power BI project, so use the tar line, which leaves out the virtual environment and the Power BI cache:

```bash
tar -C ../<that folder> --exclude=.venv --exclude=cache.abf --exclude=localSettings.json -cf - capstone | tar -xf -
```

From a task in another module, use `-C ../../<module folder>/<task folder>`. Then open the `.pbip` and select Refresh: the cache was left behind on purpose.

Each of your own tasks adds a section to `capstone/PROGRESS.md`: what you did, which backlog items it delivered and what is left.

## Re-planning

Plans change. If a task is too big or the data surprises you, talk to your mentor, usually at a Friday demo. When you agree a change:

1. Update `capstone/PLAN.md` in your current task folder, and raise `Plan version` by one.
2. Only tasks you have not started are swapped or removed. Tasks you have started stay on your record, with your work and their reviews.
3. A change may not remove one of the nine required parts, and each week must still fit its hours.
4. If a new task needs an idea the course never taught, your mentor adds a learn card before it.

Staff then create the new tasks with the same script.

## The AI rules

| Tool | When | What you record |
|---|---|---|
| AxTutor | Every week | Nothing. It teaches and quizzes; it does not write your work. |
| Chat AI, such as ChatGPT, Claude or Gemini | Every week of the capstone, to explain, review or suggest | Each use in `AI_LOG.md` in the task folder: what you asked, what it said, what you kept, what you changed, and what was wrong |
| A coding agent (an AI tool that edits your files and runs commands) | **From week 26 only**, after CP3's card on working with an agent, and only in the tasks that say so | Each use in `capstone/AGENT_LOG.md`, in six parts (below) |

No AI at all for concept checks, Explain-it answers, the timed tests, the mock interviews, gate answers and the defence.

**Why no agent in weeks 24 and 25?** You build the core yourself: the star, the model, the measures and their tests. At the defence you must explain every number on the page, so you build them.

The guide [`../setup/coding-agent.md`](../setup/coding-agent.md) says what an agent may do in an analysis project. You write the spec in `capstone/agent-brief.md`, ask for a plan only, let the agent make one small change, read the whole diff, and test it yourself. The agent never edits your Power BI model: a measure it suggests is tested in DAX query view against SQL or Python before you add it. Each `AGENT_LOG.md` entry has six parts:

```
## 2027-06-21 · Forecast of next month's hires
Brief:    capstone/agent-brief.md, section "Forecast": a 3-month moving average with its test
Plan:     the agent's plan in three lines, and the one thing I changed in it
Diff:     the files it changed, from git diff --stat
Kept:     python/forecast.py and tests/test_forecast.py
Rejected: a new package for plotting; I kept matplotlib
Tested:   uv run pytest -q, 9 passed; the forecast for May against the actual, 4% apart
```

The log lives in `capstone/` and is copied forward with it, so it grows from task to task.

## Where your data and files go

- **Data** lives in `~/pbi-data/capstone/`, never in the repository. Your brief or its script downloads or writes it there. Commit only samples of at most 200 rows in `capstone/sample/`.
- **SQL Server**: the database `capstone` on `localhost\SQLEXPRESS`, with the schemas `stage` (raw loads), `dw` (the star) and `report` (the views Power BI reads), as in ShopQuery (P3).
- **Inside `capstone/`**, copied forward: `PLAN.md`, `PLAN-REVIEW.md`, `PROGRESS.md`, `discovery.md`, `DATA.md` and `sample/` from CP1; then your SQL (`sql/` or `warehouse/`), the Power BI project with `measures/`, `queries/`, `model.md` and `report.md`, your Python project, `agent-brief.md` and `AGENT_LOG.md` from week 26, and `TWO-PAGE-REPORT.md` (the two-page report), `DECK.md` and `README.md` in week 28. Not `REPORT.md`: Windows ignores capital letters in file names, so it would overwrite `report.md`.
- **In each task folder, outside `capstone/`**: `evidence.md`, `AI_LOG.md` when you used chat AI, and the files a task names, such as `EXPLAIN.md`, `concept-check.md`, `demo.md` or `DEFENCE.md`.

Never commit data, a `.pbix`, a password or a connection string with a password.

## Dates to keep

- **Friday demos** in weeks 24 and 25: show your mentor one measure from a source row to the card, with its SQL proof. Find them on Calendar and answer Going. An optional demo and mentor review in week 27.
- **No coding agent before week 26.**
- **Your Fabric trial ends in week 28.** It started on day 1 of week 20 and lasts 60 days. Publish in week 27, and demo from Power BI Desktop at the defence. If your trial was refused or ended, follow the Desktop-only route that your plan names.
- **Week 28**: the timed SQL and Excel tests on Monday, the mock case interview and the mock Power BI take-home walkthrough on Tuesday or Wednesday, the final defence on Thursday or Friday.

## What "done" means

Your capstone is done when:

1. every one of your own tasks has passed its review;
2. your star is reconciled to the source, with the counts in `evidence.md`;
3. every measure on your report has a `.dax` file and a matching SQL result in `evidence.md`;
4. your main number is proved by a second route outside the model, within the tolerance you stated;
5. your Python analysis gives an interval or a test for the main finding;
6. two people have used your report, and you fixed what they found; the report has a phone layout and passes the accessibility checks;
7. every coding-agent change is in `capstone/AGENT_LOG.md`;
8. `capstone/TWO-PAGE-REPORT.md` (two pages), your deck and `capstone/README.md` let a stranger follow your answer, with the data credit;
9. you have passed the final defence by explaining your own work without AI.

## Help

- Each task's Stuck? lines, and AxTutor.
- Your mentor, at the Friday demo or in office hours. Raise a task that runs over its hours early, not on the last day.
