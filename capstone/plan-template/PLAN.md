# Capstone plan: <your case title>

> **How to use this file.** In CP1 task 7, copy it to `capstone/PLAN.md` in your task folder: `cp ~/pbi-kit/capstone/plan-template/PLAN.md capstone/PLAN.md`. Each CP1 task from 7 to 14 fills one or two parts. The table "Which task fills which part" in the kit's `capstone/README.md` lists them.
> Keep every `##` and `###` heading exactly as it is, in this order. The script that turns your approved plan into your own tasks finds each part by its heading.
> Lines that start with `>` are guidance. The script ignores them, so you may delete them or leave them. Replace every `<...>` and every "replace this".
> Never put real personal data in the plan: no real names, phone numbers, emails or addresses. Stakeholders and users have made-up first names or a role.

Student id: <your-id>
Brief: <bike-share | flight-delays | hotel-cancellations | staff-turnover | own case>
Plan version: 1
Mentor approval: <not yet; after CP1 task 14: approved by <mentor's name> on <date>, plan version <N>>

## Business case

> CP1 task 7. Write 3 to 5 sentences: the business, the stakeholder's role, their request word for word (in quotation marks), the decision it feeds, and your two reasons for choosing this case. One reason names a skill from your `job-ads.md`.

<3 to 5 sentences>

### Not in this capstone

> At least three things you will not build, such as live data, a phone app or a forecast for every product.

- <one thing>
- <a second thing>
- <a third thing>

## Question

> CP1 task 7 drafts it; task 8 rewrites it after the discovery interview. Fill in all five parts, then write the whole question in one sentence that ends with a question mark.

| Part | Your answer |
|---|---|
| Measure | <what is counted or added up, with its unit> |
| Population | <which rows: which customers, stations, flights or staff> |
| Period | <the dates, for example 1 July 2025 to 30 June 2026> |
| Comparison | <against what: last year, another group, a target> |
| Decision | <what the stakeholder will do differently with the answer> |

Question: <one sentence?>

## Stakeholder and requirements

> CP1 task 8, after the discovery interview with your mentor as the stakeholder.

### Users

> 1 to 3 users. Each has a made-up first name or a role, the decision they make with your report, how often they make it, and how fresh the data must be.

| User | Role | Decision they make | How often | Freshness they need |
|---|---|---|---|---|
| <name> | <role> | <decision> | <how often> | <for example "last month's data by the 3rd"> |

### Requirements

> 5 to 8 rows. Write each need as "As <role>, I need <what> so that <decision>". At least one row defines a number exactly, and at least one records something the stakeholder does not need.

| ID | Need | Priority | How they will know it is met |
|---|---|---|---|
| R1 | As <role>, I need <what> so that <decision> | <Must, Should or Could> | <a check> |

### Open questions

> Anything the interview left unclear, and who can answer it.

- <question, and who can answer it>

## Metric tree

> CP1 task 9. The goal metric at the top, 2 to 4 drivers below it, inputs a team can act on at the leaves. Write how each branch combines on its arrow (`x`, `+`, `/`, `-`). Mark one counter-metric that must not get worse. Check that it draws in the Mermaid Live Editor.

```mermaid
flowchart TD
    G["<goal metric>"]
    D1["<driver 1>"]
    D2["<driver 2>"]
    I1["<input 1>"]
    I2["<input 2>"]
    C["<counter-metric: must not get worse>"]
    D1 -- "x" --> G
    D2 -- "x" --> G
    I1 -- "/" --> D1
    I2 -- "+" --> D2
    C -. watch .-> G
```

## KPI cards

> CP1 task 9. 3 to 5 cards, one `###` per KPI, from the tree. Write each `Formula:` with your data's column names, and each `Trap:` from what the brief or the publisher says about the data. `Serves:` lists the requirement IDs.

### <KPI name>

- Question: <the question this KPI answers>
- Formula: <with column names>
- Grain: <what one row of the result is>
- Filter: <which rows are in and out>
- Trap: <how this number can mislead>
- Owner and target: <who owns it, and the target>
- Serves: <R1, R3>

## Main number

> CP1 task 9. Name the one KPI that answers your question, its unit, and your guess before you look at the data.

- KPI: <name, from the cards above>
- Unit: <unit>
- My guess before the data: <number>

### Second check

> Route 1 is your DAX measure in DAX query view. Route 2 does not use your model: DuckDB or pandas on the raw files, a total the publisher prints, or a hand count on one small slice. SQL on your own star does not count. Say how close the two must agree.

- Route 1: the measure `<measure name>` in DAX query view
- Route 2: <which route, on which files or which published total>
- Tolerance: <for example "equal", or "within 0.5%">

### How it could be wrong

> Three ways, each with a test.

| Kind | How it could be wrong | Test |
|---|---|---|
| Data | <for example "rows counted twice"> | <the query or check> |
| Method | <for example "an average of averages"> | <the check> |
| Reading the result | <for example "a small group looks extreme"> | <the check> |

## Data and licence

> CP1 task 10. One row per dataset. Quote the licence's key sentence from the publisher's own page in `capstone/DATA.md`; here, summarise it. Then write the credit line your report and README will carry.

| Dataset | Publisher | Link | Licence | What it asks | Paid course allowed | Personal data | Size |
|---|---|---|---|---|---|---|---|
| <name> | <publisher> | <https://...> | <licence name> | <for example "credit the publisher"> | <yes, with the quote in DATA.md> | <none, or what you drop> | <rows and MB> |

Credit line: <the credit line, as the publisher asks>

## The star

> CP1 task 11. The star you build in SQL Server (database `capstone`, schemas `stage`, `dw` and `report`) or in a lakehouse.

### Grain

> One sentence per fact table: "One row of `dw.fact_<name>` is ...", and the columns that make a row unique. Paste the grain check into `evidence.md`.

- One row of `dw.fact_<name>` is <one ... per ...>. Unique on: <columns>.

### Bus matrix

> One row per fact (one business process), one column per dimension, a tick where they meet. A dimension ticked in two rows is conformed: one key and one set of names, so one slicer filters both facts.

| Fact | Date | <dimension> | <dimension> | <dimension> |
|---|---|---|---|---|
| `dw.fact_<name>` | ✓ | ✓ | | ✓ |

### Diagram

```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_NAME : "date_key"
    DIM_ONE ||--o{ FACT_NAME : "one_key"
    FACT_NAME {
        int date_key
        int one_key
        decimal amount
    }
    DIM_DATE {
        int date_key
        date full_date
    }
    DIM_ONE {
        int one_key
        string natural_key
        string name
    }
```

### Measures

> For each KPI card: the fact columns it uses, and whether it adds up across every dimension.

| KPI | Fact columns | Adds up across every dimension? |
|---|---|---|
| <KPI> | <columns> | <yes, or which dimension it does not add up across> |

### Where it is built

> The database and schemas, or the lakehouse; the views Power BI reads. Then the 8 GB route: the fact's row count, and how you cut it if it is over about 2 million rows (fewer months, fewer columns or a summary table).

- Built in: <SQL Server database `capstone`: `stage`, `dw`, `report`; or a lakehouse>
- Power BI reads: <`report.fact_<name>`, `report.dim_<name>` ...>
- 8 GB route: <row count, and the cut if needed>

## Report pages

> CP1 task 12. 2 to 4 pages, the overview first. Under each page: the one question it answers, the requirement IDs it serves and each visual with its measures and why that chart fits. Draw the overview on the P6 grid (1280 x 720, 24-pixel margins, 16-pixel gaps, four columns 296 pixels wide), main number top left.

### Page: <Overview>

- Question: <one question>
- Serves: <R1, R2>
- Visuals: <type, measures and fields, and why>

| 296 px | 296 px | 296 px | 296 px |
|---|---|---|---|
| <main number and its comparison> | <card> | <card> | <slicer> |
| <chart> | <chart> | <chart> | <chart> |

### Page: <second page>

- Question: <one question>
- Serves: <R..>
- Visuals: <type, measures and fields, and why>
- How the reader gets here: <drillthrough, a button or the page tabs>

### Left out

> Three things you will not show, and why.

- <thing, and why>

## Required parts

> CP1 task 7 fills "What delivers it". CP1 task 13 fills "Milestone" (M1 to M5). Keep all nine rows, in this order.

| Part | What delivers it | Milestone |
|---|---|---|
| 1. A question and a named stakeholder | <what> | <M1 to M5> |
| 2. Data whose licence allows a paid course, vetted, no real personal data | <what> | <M1 to M5> |
| 3. A star in SQL Server (or a lakehouse) with a stated grain, reconciled to the source | <what> | <M1 to M5> |
| 4. A Power BI model saved as a project, every measure tested against SQL in DAX query view | <what> | <M1 to M5> |
| 5. A Python analysis that says how sure you are (an interval or a test) | <what> | <M1 to M5> |
| 6. Two extensions built with a coding agent in CP3, reviewed and logged | <what> | <M3> |
| 7. A report in use: two-user usability test, accessibility, phone layout, published while the trial runs or the Desktop-only route | <what> | <M1 to M5> |
| 8. The main number checked a second way | <what> | <M1 to M5> |
| 9. A recommendation: the two-page report, the talk and the defence | <what> | <M5> |

## Milestones

### Backlog

> CP1 task 13. Items of 1 to 3 hours, most important first. ID W01, W02 and on. Required part: the number of the row in `## Required parts` (1 to 9), or "none". Requirements: the IDs from `### Requirements`. Priority: Must, Should or Could. Hours: your likely hours plus 20%. Done when: one checkable line. Every required part needs at least one Must item.
> Each idea under `### Ideas the course has not taught me` gets a 1-hour item to learn it, in the milestone of the first item that needs it.

| ID | Work | Required part | Requirements | Priority | Hours | Done when |
|---|---|---|---|---|---|---|
| W01 | <work> | <1 to 9> | <R1> | Must | <1 to 3> | <checkable line> |

### M1 (week 24)

> About 17 hours: load and clean the data safe to re-run, the star, its reconciliation, the model and base measures tested against SQL. No item uses a coding agent.

- Items: <W01, W02 ...>
- Total hours: <number>
- At the demo I will show <one sentence>

### M2 (week 25)

> About 10 hours: the other KPIs, how sure you are (an interval or a test), the report pages, and the main number's second check. No item uses a coding agent. Review fixes (3 hours) and the Friday demos (2 hours) are added for you.

- Items: <W.., W.. ...>
- Total hours: <number>
- At the demo I will show <one sentence>

### M3 (week 26)

> About 12 hours: two extensions (for example a forecast, a segmentation or an automated refresh), each marked "with a coding agent" here and in its backlog row, with their review and tests.

- Items: <W.., W.. ...>
- Total hours: <number>
- At the demo I will show <one sentence>

### M4 (week 27)

> About 13 hours: row-level security if audiences differ, publishing while the trial runs (or the Desktop-only route), performance, the usability test with two people, accessibility and the phone layout, a data dictionary. The demo and mentor review (1 hour) is added for you.

- Items: <W.., W.. ...>
- Total hours: <number>
- At the demo I will show <one sentence>

### M5 (week 28)

> About 7 hours: the two-page report, the deck and talk, and the portfolio page. The final defence (3 hours) is added for you.

- Items: <W.., W.. ...>
- Total hours: <number>
- At the demo I will show <one sentence>

## Risks

> CP1 task 13. Three risks: what could go wrong, how likely it is (low, medium or high), and what you will do.

| Risk | How likely | What I will do |
|---|---|---|
| <risk> | <low, medium or high> | <response> |

### Ideas the course has not taught me

> Every idea your plan needs that no course task taught, one per line, at most three. Write "None" if there are none.

- <idea, or None>

### Laptop and accounts

> Your laptop's memory and your 8 GB route; your Fabric trial (started in week 20, it ends in week 28) and what you show if it ends or was refused: the Desktop-only route.

- Laptop: <8 GB or 16 GB; the 8 GB route from `### Where it is built`>
- Fabric trial: <started on, ends about>
- Desktop-only route: <what you show instead of the published report>
