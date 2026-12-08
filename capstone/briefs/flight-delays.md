# Flight delays: which routes and causes should we fix first?

One of the four capstone briefs. Read the [capstone README](../README.md) first: it explains the six weeks, the nine required parts, the main-number rule and the AI rules.

## The stakeholder and the request

An airline flies short and medium routes between about 350 airports. Its customer complaints keep rising, and most of them are about late arrivals. The head of operations sends you this message:

> "Customers say we are always late. I don't think we are worse than anyone else, but I can't prove it. Tell me which routes and which causes of delay we should fix first. I have money for two projects next quarter, and I choose them at the operations review at the end of the month."

- **Stakeholder:** the head of operations of the airline. You choose which of the carriers in the data is "your" airline, and compare it with the others.
- **Users:** the head of operations, who chooses two improvement projects once a quarter; the network planners, who look at a route's record every month.
- **The decision:** which two causes or routes get the improvement money next quarter.
- **The deadline:** the operations review at the end of the month.

### What the stakeholder did not say

- What "late" means: minutes after the scheduled departure or arrival, and how many.
- Whether cancelled and diverted flights count as late.
- What "fix first" means: the most late flights, the most minutes lost, or the most customers affected.
- Whether a cause the airline cannot control (the weather, air traffic control) is worth money.

Pinning these down is your discovery interview (CP1 task 8). Ask open questions: your mentor plays the head of operations and knows more than this message says.

## The data

**Reporting Carrier On-Time Performance (1987-present), Bureau of Transportation Statistics (BTS), US Department of Transportation.** The data is real: every domestic flight of the largest US airlines, one file a month, with the scheduled and actual times and the minutes of delay by cause.

| Item | What we found (checked on 26 November 2026) |
|---|---|
| Database page | `https://www.transtats.bts.gov/DatabaseInfo.asp?QO_VQ=EFD` (answered `200`) |
| One month | `https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_2026_9.zip` (September 2026, the newest month on 26 November 2026: October answered `404`). 28,110,802 bytes zipped. |
| Inside the zip | `On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2026_9.csv` (258,296,398 bytes) and `readme.html`, which describes every column |
| Rows | 570,266 flights from 1 to 30 September 2026, 12 carriers, 353 airports of departure |
| Columns | 110. The ones most briefs need: `FlightDate`, `Reporting_Airline`, `Origin`, `Dest`, `CRSDepTime`, `DepDelay`, `CRSArrTime`, `ArrDelay`, `ArrDel15`, `Cancelled`, `CancellationCode`, `Diverted`, `Distance`, and the five cause columns `CarrierDelay`, `WeatherDelay`, `NASDelay`, `SecurityDelay`, `LateAircraftDelay` (minutes) |
| Publisher | Bureau of Transportation Statistics, US Department of Transportation |

### The licence

The data is a work of the US federal government, and US federal government works are in the public domain in the United States. BTS's own data catalogue, `https://data.bts.gov/api/views/metadata/v1` (read on 26 November 2026), lists BTS's airport on-time and delay-cause datasets with the licence:

> "Public Domain U.S. Government"

So you may use it in a paid course. Public-domain data needs no credit by law, but the course credits every source. Before you plan, open the BTS and DOT policy pages yourself and copy the public-domain sentence you find into `DATA.md`; our automated check could not open them. Credit line for your report and README:

```text
Source: US Department of Transportation, Bureau of Transportation Statistics, Reporting Carrier On-Time Performance (1987-present), September 2026.
```

### Download it into `~/pbi-data/capstone/`

In Git Bash (28 MB to download, 258 MB unzipped):

```bash
mkdir -p ~/pbi-data/capstone && cd ~/pbi-data/capstone
curl -o ontime-2026-09.zip "https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_2026_9.zip"
unzip -o ontime-2026-09.zip
mv "On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2026_9.csv" ontime-2026-09.csv
ls -l
```

You should see `ontime-2026-09.csv` at about 258 MB. Delete the zip once the CSV is there. Never commit either: only a sample of at most 200 rows, and only the columns you use, goes in `capstone/sample/`.

## Known problems of the data

Check each one in your profile (CP1 task 10), and use them for the `Trap:` lines of your KPI cards. Counts are for September 2026.

- Every line ends with a comma, so tools find a 110th column with no name and no values. Drop it.
- 4,864 flights were cancelled (0.85%) and 1,811 were diverted. They have no arrival delay, so an average of `ArrDelay` leaves them out without telling you.
- BTS counts a flight as late when it arrives 15 minutes or more after schedule (`ArrDel15` = 1). An average of `ArrDelay` mixes early flights (negative values: 339,623 of them) with late ones.
- The five cause columns are filled only for flights at least 15 minutes late (128,833 flights). They hold minutes, not flights: one late flight can have minutes in three causes.
- Late aircraft delay (a plane arriving late from its previous flight) is the largest cause by minutes. It is a result of an earlier delay, so it can hide where a delay started.
- Times such as `CRSDepTime` are local times written as `hhmm` numbers (`0905`), in each airport's own time zone.
- `Reporting_Airline` is a code (`WN`, `AA`, `DL` ...). A carrier can fly for a larger airline under that airline's brand: the data shows the carrier that operated the flight.

## Does it answer the question?

Yes. In September 2026, 77.1% of the flights that arrived were on time (less than 15 minutes late), and the 12 carriers ranged from 73.0% to 81.9%. The busiest routes had between 34% and 50% of their flights late. The cause columns split the late minutes: late aircraft about 3.7 million minutes, the carrier itself about 2.7 million, the air traffic system about 2.2 million, the weather about 0.4 million, security under 10,000. Your plan turns that into the two projects for your airline, and Python says how sure you are that a route is really worse.

## Suggested second check for your main number

Route 2, outside your model: **BTS's published on-time figure** for your carrier and month, from the BTS airline on-time statistics on `https://www.transtats.bts.gov/` (the "On-Time Performance" summary tables), or from DOT's monthly Air Travel Consumer Report. We could not read the published September 2026 figure from this machine on 26 November 2026, so find it on the day you plan and write its address in `DATA.md`. Published figures may count diverted flights differently: state your tolerance (for example 0.5 percentage points) and explain any difference. A DuckDB count on the raw CSV is a second route as well.

## What you must build

| Required part | Flight delays |
|---|---|
| 1. A question and a named stakeholder | Your question for the head of operations: which routes or causes, measured how |
| 2. Data whose licence allows a paid course, vetted, no real personal data | The BTS file, the licence quoted, the profile and the problems above in `DATA.md`. No passenger data: flights only. |
| 3. A star in SQL Server (or a lakehouse) with a stated grain, reconciled to the source | For example `dw.fact_flight` (one row per scheduled flight: carrier, flight number, date, origin), with `dw.dim_carrier`, `dw.dim_airport` used twice (origin and destination, as in P4), `dw.dim_date` and a time-band dimension; a second fact `dw.fact_delay_cause` (one row per late flight per cause, with minutes) and a bus matrix |
| 4. A Power BI model saved as a project, every measure tested against SQL | Measures such as `Flights`, `On-Time Arrivals %`, `Cancelled %`, `Delay Minutes` by cause, each with a `.dax` file and its SQL result |
| 5. A Python analysis that says how sure you are | For example an interval for the on-time rate of your airline's ten busiest routes, or a test of whether one route is worse than the network |
| 6. Two extensions with a coding agent | For example a route map page, or the same analysis on a second month to see if the ranking holds |
| 7. A report in use | An overview for the head of operations and a route page the planners can read on a phone, tested with two people |
| 8. The main number checked a second way | BTS's published on-time figure, or a DuckDB count on the raw file |
| 9. A recommendation | The two projects to fund, with the minutes or flights each would save, in the two-page report and the talk |

## Out of scope

- International flights (the data has domestic flights only).
- Passengers and their complaints (the data has no passenger counts).
- Predicting tomorrow's delays for one flight.
- Fares, costs and the airline's income.

## On an 8 GB laptop

One month is 570,266 flights and 258 MB of CSV with 110 columns. Read it with DuckDB first and keep only the 20 or so columns you need (`COPY (SELECT ... FROM '...csv') TO 'flights-2026-09.csv' (HEADER)`), then load that smaller file into SQL Server with `BULK INSERT`. DuckDB writes LF line endings, so use `ROWTERMINATOR = '0x0a'`, as in P3. Power BI imports the `report` views. Do not load more than three months on 8 GB.

## Cost

**₹0.** The data and every tool are free. Publishing uses your Fabric trial, or the Desktop-only route.

## Stretch ideas

1. Load three months, and check whether a route that was bad in July was still bad in September.
2. Add the departure time band (morning, afternoon, evening): do delays build up through the day?
3. Show how much of your airline's late-aircraft delay started on an earlier flight of the same plane, using `Tail_Number`.

## What the defence must show

1. The question, the head of operations and the decision at the operations review.
2. Your definition of "late", and one route's on-time rate traced from a row in the raw file to the card on your overview page.
3. Your main number proved a second way, with the difference and its reason.
4. How sure you are that your worst route is really worse, and what would change your mind.
5. The usability finding that changed your report most.
6. Your two projects, and the number that would show next quarter whether they worked.
