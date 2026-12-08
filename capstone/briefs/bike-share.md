# Bike share: where should the vans go in the morning?

One of the four capstone briefs. Read the [capstone README](../README.md) first: it explains the six weeks, the nine required parts, the main-number rule and the AI rules.

## The stakeholder and the request

A city bike-share scheme has about 800 docking stations. People take a bike from one station and leave it at another. Every morning, commuters ride from the docking stations near the big railway stations to the offices, so the stations by the railway run empty and the stations by the offices fill up. Vans move bikes back (this is called rebalancing). The operations manager sends you this message:

> "Bikes are never where people want them in the morning. Our van crews spend the early shift guessing. I want to know where the vans should go: which stations to fill, which to empty, and how many bikes. I am planning next month's van rota on the first Monday of the month."

- **Stakeholder:** the operations manager of the scheme.
- **Users:** the operations manager, who plans the van rota once a month; the van-crew supervisor, who picks the first stations for each van at 06:00 every weekday.
- **The decision:** which stations each van visits first on weekday mornings, and how many bikes it brings or takes away.
- **The deadline:** the rota meeting on the first Monday of the month after your capstone.

### What the stakeholder did not say

- What "the morning" means: which hours, and whether weekends count.
- What "where people want them" means. The data holds journeys that happened. It does not show a person who found an empty station and walked away.
- Whether electric bikes count the same as classic bikes.
- How many vans there are, and how many bikes a van carries.

Pinning these down is your discovery interview (CP1 task 8). Ask open questions: your mentor plays the operations manager and knows more than this message says.

## The data

**Santander Cycles journey data, Transport for London (TfL).** The data is real: every hire in London's scheme, published in files of about two weeks each. You play the analyst for a scheme like it; the stations are London's.

| Item | What we found (checked on 26 November 2026) |
|---|---|
| File list | `https://cycling.data.tfl.gov.uk/` (a list of every file; the journey files are under `usage-stats/`) |
| Files for one month | `usage-stats/443JourneyDataExtract01May2026-16May2026.csv` (71,131,963 bytes) and `usage-stats/444JourneyDataExtract17May2026-31May2026.csv` (72,764,192 bytes). Both answered `200`. These were the newest files on 26 November 2026; a newer month may be there when you read this. |
| Rows | 863,017 journeys in May 2026, from 801 start stations; 802 stations once you add the end stations (the extra one is a workshop, below) |
| Columns | 11: `Number` (the journey id), `Start date`, `Start station number`, `Start station`, `End date`, `End station number`, `End station`, `Bike number`, `Bike model` (`CLASSIC` or `PBSC_EBIKE`), `Total duration` (text, such as `6m 1s`), `Total duration (ms)` |
| Station places | The BikePoint API, `https://api.tfl.gov.uk/BikePoint`, returned 801 docking stations with their latitude, longitude and number of docks, with no key (2.2 MB of JSON) |
| Publisher | Transport for London |

### The licence

TfL's open data is published under its transport data terms, `https://tfl.gov.uk/corporate/terms-and-conditions/transport-data-service`. The page says (read on 26 November 2026):

> "These licence terms and conditions apply to TfL's free transport data service and are based on version 2.0 of the Open Government Licence with specific amendments for Transport for London"

and, under "You are free to":

> "Exploit the Information commercially and non-commercially for example, by combining it with other Information, or by including it in Your own product or application"

So you may use it in a paid course, if you credit it as the terms ask. Credit line for your report and README:

```text
Powered by TfL Open Data. Contains OS data © Crown copyright and database rights 2016 and Geomni UK Map data © and database rights [2019].
```

The second sentence is needed only if you use the station places from the BikePoint API.

### Download it into `~/pbi-data/capstone/`

In Git Bash (about 145 MB, a few minutes):

```bash
mkdir -p ~/pbi-data/capstone && cd ~/pbi-data/capstone
curl -O https://cycling.data.tfl.gov.uk/usage-stats/443JourneyDataExtract01May2026-16May2026.csv
curl -O https://cycling.data.tfl.gov.uk/usage-stats/444JourneyDataExtract17May2026-31May2026.csv
curl -s https://api.tfl.gov.uk/BikePoint -o bikepoint.json
ls -l
```

You should see the two CSV files at about 71 MB and 73 MB. Never commit them: only a sample of at most 200 rows goes in `capstone/sample/`.

## Known problems of the data

Check each one in your profile (CP1 task 10), and use them for the `Trap:` lines of your KPI cards. Counts are for May 2026.

- `Start station number` has leading zeros (`001049`). Read it as text, or `001049` and `1049` become one station by accident.
- 3 journeys in the May files start on 1 June at 00:00. Decide which month a journey belongs to (by its start), and say so.
- 6,672 journeys last under 60 seconds: a bike taken out and put straight back.
- 534 journeys last over 24 hours; the longest is 386 hours. A lost or broken bike is not a commuter.
- 32,225 journeys start and end at the same station: a round trip moves no bike.
- `Total duration` is text; `Total duration (ms)` is the number to use.
- Monday 4 May and Monday 25 May 2026 are bank holidays in England. Their mornings have about a quarter of a normal weekday's hires, so they pull every weekday average down. Leave them out, or say why you keep them. GOV.UK lists them in `https://www.gov.uk/bank-holidays.json`.
- 92 journeys end at station `010626`, "Mechanical Workshop Penton": bikes taken in for repair, not riders. It is the one end station that is never a start station, so build `dim_station` from both the start and the end columns.
- The files end each line with CR LF (Windows line endings), unlike the kit's files. In `BULK INSERT`, write `ROWTERMINATOR = '0x0d0a'`: P3's `'0x0a'` is for LF files.
- A few file names share a day (for example `01Mar2026-15Mar2026` and `15Mar2026-31Mar2026`). If you load more than one month, check that no `Number` appears twice.
- The journeys show demand that was met. A station that is empty at 08:00 shows few departures, even if many people wanted a bike.

## Does it answer the question?

Yes. For weekday journeys starting from 07:00 to 09:59 in May 2026, departures minus arrivals per station gives each station's net loss of bikes. The station that lost the most bikes lost about 3,500 more than it received over the month's weekday mornings; the station that gained the most gained about 2,000. Your plan turns that into a list for the vans, and Python says how sure you are of each station's average.

## Suggested second check for your main number

Route 2, outside your model: **DuckDB on the raw journey files.** Your main number is about stations, so write the same rule again from your KPI card, straight on the two CSV files in `~/pbi-data/capstone/`, not on your star. For example, the morning net loss of the top 10 stations, or of one station on one morning (a hand count). State the tolerance: "equal" for counts.

Check the journey total as well, against **TfL's published daily hire counts**. The London Datastore page "Number of Bicycle Hires" (`https://data.london.gov.uk/dataset/number-of-bicycle-hires-2r84d`; the old address `.../number-bicycle-hires` redirects there) offers a workbook whose name changes each month: `tfl-daily-cycle-hires-oct26-update.xlsx` on 1 December 2026. Open it in Excel. Its `Data` sheet has the column headers in row 6: one row per day (`Day`, `Number of Bicycle Hires`) and one row per month (`Month`, `Number of Bicycle Hires`). On 1 December 2026 it gave 862,908 hires for May 2026; the two journey files hold 863,014 journeys that start in May, 106 more (0.01%). The workbook notes that daily figures "are subject to small incremental changes", so a tolerance of 0.1% is fair. This checks your load, not a station's net loss. If your main number is a total of journeys, it is your route 2.

## What you must build

| Required part | Bike share |
|---|---|
| 1. A question and a named stakeholder | Your question for the operations manager: which stations, which hours, how many bikes |
| 2. Data whose licence allows a paid course, vetted, no real personal data | The TfL files, the terms quoted, the profile and the problems above in `DATA.md`. The journeys carry no customer id. |
| 3. A star in SQL Server (or a lakehouse) with a stated grain, reconciled to the source | For example `dw.fact_journey` (one row per journey), with `dw.dim_station` used twice (start and end: a role-playing dimension, as in P4), `dw.dim_date` and an hour dimension; a summary fact `dw.fact_station_hour` (one row per station per day per hour, with departures and arrivals) and a bus matrix that shows the shared dimensions |
| 4. A Power BI model saved as a project, every measure tested against SQL | Measures such as `Departures`, `Arrivals`, `Net Loss` and `Average Weekday Net Loss`, each with a `.dax` file and its SQL result |
| 5. A Python analysis that says how sure you are | For example a 95% interval for each top station's average weekday net loss, across the weekdays of the month |
| 6. Two extensions with a coding agent | For example the station places on a map page, or a forecast of next week's net loss per station |
| 7. A report in use | An overview for the manager and a station page the van supervisor can read on a phone, tested with two people |
| 8. The main number checked a second way | DuckDB on the raw files, or a hand count; the journey total against TfL's published daily hires |
| 9. A recommendation | The ten stations to fill and the ten to empty, with the number of bikes each, in the two-page report and the talk |

## Out of scope

- Live dock status and live van tracking.
- Planning the van routes street by street (a routing problem the course does not teach).
- Prices, memberships and the scheme's income.
- Weekends and evenings, unless your interview says otherwise.

## On an 8 GB laptop

One month is about 863,000 journeys and 145 MB of CSV: load it into SQL Server with `BULK INSERT`, as in P3. Let Power BI import the `report` views of the summary fact (about 800 stations x 24 hours x 31 days, at most about 600,000 rows) and the station dimension, not every journey. Close Excel before a refresh. Do not load more than two months on 8 GB.

## Cost

**₹0.** The data, the API and every tool are free. Publishing uses your Fabric trial, or the Desktop-only route.

## Stretch ideas

1. Join the BikePoint API's number of docks per station, and show how many hours a station would be empty or full.
2. Compare electric and classic bikes: do e-bike riders start from different stations?
3. Load April as well, and check that the morning pattern of May holds in a second month.

## What the defence must show

1. The question, the operations manager and the decision on the first Monday.
2. One station's net loss, traced from a journey row in the raw file to the card on your overview page.
3. Your main number proved a second way, in DuckDB on the raw files or by a hand count, with the difference.
4. How sure you are: the interval for one top station, and what would change your mind.
5. The usability finding that changed your report most.
6. Your recommendation for the vans, and the number that would show next month whether it worked.
