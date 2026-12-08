# Hotel cancellations: should we change the deposit rules?

One of the four capstone briefs. Read the [capstone README](../README.md) first: it explains the six weeks, the nine required parts, the main-number rule and the AI rules.

## The stakeholder and the request

A hotel group runs two hotels: a city hotel and a resort hotel by the sea. Guests book months ahead through travel agents, the hotels' own website and companies. Many bookings are cancelled, a share of them on the day of arrival, and the hotels then hold empty rooms they could have sold. The revenue manager sends you this message:

> "Too many bookings are cancelled. Finance wants a deposit on every booking; the sales team says that would scare guests away. Should we change the deposit rules? I take a proposal to the general managers of both hotels next month."

- **Stakeholder:** the revenue manager of the group.
- **Users:** the revenue manager, who sets the booking rules each season; the two hotels' general managers, who approve a change and watch its effect each month.
- **The decision:** whether to change the deposit rules, for which bookings, and at which hotel.
- **The deadline:** the general managers' meeting next month.

### What the stakeholder did not say

- What "too many" means: compared with what, and counted how (bookings, nights or money).
- Whether a no-show (a guest who never arrives) counts as a cancellation.
- Which bookings a new rule would cover: all, or only certain channels, lead times or seasons.
- What a cancelled room costs the hotel, and whether it is often sold again.

Pinning these down is your discovery interview (CP1 task 8). Ask open questions: your mentor plays the revenue manager and knows more than this message says.

## The data

**Hotel booking demand datasets**, by Nuno Antonio, Ana de Almeida and Luis Nunes, published with their article in *Data in Brief*, volume 22 (2019), pages 41 to 49, doi `10.1016/j.dib.2018.11.126`. The data is real bookings of two hotels in Portugal: H1 is the resort hotel and H2 the city hotel. Each row is one booking with arrival dates from 1 July 2015 to 31 August 2017.

| Item | What we found (checked on 26 November 2026) |
|---|---|
| Article | `https://doi.org/10.1016/j.dib.2018.11.126`; also in PubMed Central as `PMC6297060` |
| Data file | `https://ars.els-cdn.com/content/image/1-s2.0-S2352340918315191-mmc2.zip` (the article's supplementary file; answered `200`, 1,361,767 bytes) |
| Inside the zip | `H1.csv` (8,060,044 bytes, 40,060 bookings) and `H2.csv` (15,983,819 bytes, 79,330 bookings), and a `__MACOSX/` folder that is not data |
| Columns | 31, the same in both files: `IsCanceled`, `LeadTime`, `ArrivalDateYear`, `ArrivalDateMonth`, `ArrivalDateWeekNumber`, `ArrivalDateDayOfMonth`, `StaysInWeekendNights`, `StaysInWeekNights`, `Adults`, `Children`, `Babies`, `Meal`, `Country`, `MarketSegment`, `DistributionChannel`, `IsRepeatedGuest`, `PreviousCancellations`, `PreviousBookingsNotCanceled`, `ReservedRoomType`, `AssignedRoomType`, `BookingChanges`, `DepositType`, `Agent`, `Company`, `DaysInWaitingList`, `CustomerType`, `ADR`, `RequiredCarParkingSpaces`, `TotalOfSpecialRequests`, `ReservationStatus`, `ReservationStatusDate`. The article describes each one. |
| Money | `ADR` (average daily rate) is in euros: keep the source's currency and say so once |

### The licence

The article says (read in PubMed Central's full text on 26 November 2026):

> "This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)."

The data file is the article's supplementary material, published with it; the article names no other licence for it. CC BY 4.0 allows any use, commercial included, with credit. Credit line for your report and README:

```text
Data: Antonio, N., de Almeida, A. and Nunes, L. (2019). Hotel booking demand datasets. Data in Brief, 22, 41-49. https://doi.org/10.1016/j.dib.2018.11.126. Licence: CC BY 4.0.
```

Use the publisher's file above, not a copy of it on another website.

### Download it into `~/pbi-data/capstone/`

In Git Bash (1.4 MB):

```bash
mkdir -p ~/pbi-data/capstone && cd ~/pbi-data/capstone
curl -o hotel-bookings.zip "https://ars.els-cdn.com/content/image/1-s2.0-S2352340918315191-mmc2.zip"
unzip -o hotel-bookings.zip H1.csv H2.csv
ls -l
```

You should see `H1.csv` at 8,060,044 bytes and `H2.csv` at 15,983,819 bytes. Never commit them: only a sample of at most 200 rows per file goes in `capstone/sample/`.

## Known problems of the data

Check each one in your profile (CP1 task 10), and use them for the `Trap:` lines of your KPI cards.

- There is no booking id. 6,092 rows of H1 and 25,902 rows of H2 are exact copies of another row. They may be separate bookings made together (a group); decide what you do with them, and say why.
- `Agent` and `Company` hold the text `NULL` when there is none (in H2, `Company` is `NULL` in 75,641 of 79,330 rows), and their values are padded with spaces. `Country` is `NULL` in 464 resort and 24 city bookings.
- `Children` is `NA` in 4 city bookings.
- `ADR` is negative in 1 booking, and one city booking has an `ADR` of 5,400 euros when the resort's highest is 508.
- `Meal` has `Undefined` in 1,169 resort bookings; the article explains what `Undefined` and `SC` mean.
- 180 bookings have no adults, no children and no babies.
- The arrival date is in three columns, with the month as an English word (`August`). Build a real date before you join a date dimension.
- `IsCanceled` is 1 for both cancellations and no-shows; `ReservationStatus` (`Canceled`, `No-Show`, `Check-Out`) tells them apart.
- Compare the cancellation rate by `DepositType` before you trust it. One deposit type behaves the opposite way to what you would expect. Find out why before you recommend anything.
- The article says the hotels and guests cannot be identified: "Since this is hotel real data, all data elements pertaining hotel or costumer identification were deleted." (The spelling is the article's.) Agents and companies are codes.

## Does it answer the question?

Yes. 27.8% of the resort's bookings and 41.7% of the city hotel's bookings have `IsCanceled` = 1, and the rate climbs with lead time: from 6.5% for resort bookings made 0 to 7 days ahead to 41.6% for bookings made more than 180 days ahead (12.2% to 64.1% at the city hotel). `DepositType`, `LeadTime`, `MarketSegment` and `DistributionChannel` let you compare the groups a new deposit rule would cover. Your plan turns that into a proposal, and Python says how sure you are of each difference.

## Suggested second check for your main number

Route 2, outside your model: **pandas or DuckDB on the raw `H1.csv` and `H2.csv`**, with the article's published row counts (40,060 and 79,330 bookings) as the first line of the check. A hand count of one month at one hotel (for example arrivals in August 2016, counted and filtered in DuckDB) is a second route as well. State the tolerance: "equal" for counts.

## What you must build

| Required part | Hotel cancellations |
|---|---|
| 1. A question and a named stakeholder | Your question for the revenue manager: which bookings, which deposit rule, which hotel |
| 2. Data whose licence allows a paid course, vetted, no real personal data | The article's files, CC BY 4.0 quoted, the profile and the problems above in `DATA.md` |
| 3. A star in SQL Server (or a lakehouse) with a stated grain, reconciled to the source | For example `dw.fact_booking` (one row per booking), with `dw.dim_hotel`, `dw.dim_date` used twice (arrival date and status date, as in P4), `dw.dim_channel` (market segment and distribution channel), `dw.dim_deposit` and `dw.dim_country`; a second fact `dw.fact_room_night` (one row per booking per night stayed) for nights and money, and a bus matrix |
| 4. A Power BI model saved as a project, every measure tested against SQL | Measures such as `Bookings`, `Cancellations`, `Cancellation Rate`, `Nights Lost` and `Revenue Lost`, each with a `.dax` file and its SQL result |
| 5. A Python analysis that says how sure you are | For example an interval for the cancellation rate of each lead-time band, or a test of whether a deposit type changes the rate once lead time is the same |
| 6. Two extensions with a coding agent | For example a what-if page for a new rule, or a simple model that scores a booking's chance of being cancelled |
| 7. A report in use | An overview for the revenue manager and a page per hotel the general managers can read on a phone, tested with two people |
| 8. The main number checked a second way | pandas or DuckDB on the raw files, or a hand count of one month |
| 9. A recommendation | Change the rule or not, for which bookings, with the nights or money it would save, in the two-page report and the talk |

## Out of scope

- Setting room prices (revenue management beyond deposits).
- Overbooking rules (selling more rooms than the hotel has).
- Individual guests: the data has none, and the report shows groups only.
- Any hotel or year outside the data.

## On an 8 GB laptop

119,390 bookings and 24 MB of CSV fit on any laptop. The room-night fact has 409,257 rows (one per night booked; 715 bookings have no nights), still small. Load into SQL Server with `BULK INSERT`, as in P3.

## Cost

**₹0.** The data and every tool are free. Publishing uses your Fabric trial, or the Desktop-only route.

## Stretch ideas

1. Separate no-shows from cancellations, and ask whether a deposit rule would change each one.
2. Add the season: does a rule that suits August suit February?
3. Score each booking's chance of being cancelled with a simple model in Python, and check it on bookings it never saw.

## What the defence must show

1. The question, the revenue manager and the decision at next month's meeting.
2. One cancellation rate traced from a row in `H2.csv` to the card on your overview page.
3. Your main number proved a second way, with the result.
4. How sure you are of the difference your recommendation rests on, and what would change your mind.
5. What you found about the deposit type that behaves the opposite way, and how it changed your answer.
6. Your recommendation, and the number that would show in three months whether it worked.
