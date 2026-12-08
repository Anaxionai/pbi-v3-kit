# ChurnWatch data: StudyLoop subscribers (P10)

> **This data is made up.** StudyLoop is not a real company, and no row belongs to a real person.
> The names, email addresses and phone numbers look like personal data on purpose: treat them as if they were real.

StudyLoop is a made-up learning app. People pay for it every month on one of three plans: Basic, Standard or Premium.
This folder makes two and a half years of its history, from May 2024 to October 2026, as six CSV files.
ChurnWatch (P10) reads them to find out why subscribers leave.

Each student makes their own data from their student id, so no two students have the same numbers.
The same id always gives exactly the same files, on any computer and with any Python from 3.12 on, so your mentor can make your data again and check your results.

## What is in this folder

| File | What it is |
|---|---|
| `make_subscribers.py` | The generator. It uses only the Python standard library, so it installs nothing. |
| `test_make_subscribers.py` | Tests for the generator (`pytest`). |
| `README.md` | This file. |

## Make your data

Run this in Git Bash. Put your own student id (your GitHub username in lower case) after `--student`.

```bash
uv run ~/pbi-kit/data/churnwatch/make_subscribers.py --student <your-id>
```

It writes six files into `~/pbi-data/churnwatch/` (in Windows: `C:\Users\<you>\pbi-data\churnwatch`), outside your course repository.
The data never goes into Git.

Then check the files:

```bash
uv run ~/pbi-kit/data/churnwatch/make_subscribers.py --student <your-id> --check
```

### What you should see

The first command prints one line per file and the time it took. Your numbers differ from these (this is the id `example`):

```
StudyLoop subscriber data for student example. Made up: no row belongs to a real person.
  customers.csv          24,420 rows     2.51 MB
  plans.csv                   3 rows     0.00 MB
  subscriptions.csv      25,862 rows     1.27 MB
  usage_monthly.csv     220,796 rows     5.46 MB
  tickets.csv            20,814 rows     1.03 MB
  payments.csv          220,796 rows     8.52 MB
Wrote 6 files (18.8 MB) to C:\Users\<you>\pbi-data\churnwatch in 11.2 s.
Check them with the same command plus --check.
```

The check prints `OK`. If it prints `Problem: …`, the line says what is wrong. The usual causes: the files were made with another id, or a file was opened and saved again in Excel. Run the first command again: it overwrites the six files.

### The options

| Option | Meaning | Default |
|---|---|---|
| `--student <your-id>` | Your student id: your GitHub username in lower case. Capital letters and spaces around it are ignored. | (required) |
| `--out <folder>` | The folder to write into. It is made if it does not exist. | `~/pbi-data/churnwatch` |
| `--check` | Write nothing. Read the six files in `--out` again and check the headers, the keys, the links between files, the row counts and the totals against your student id. Prints `OK` or the first problem. | off |
| `--customers <n>` | How many customers to make, from 200 to 60000. Use a small number only to try something fast; your tasks use the default. | a number from 24000 to 36000 that comes from your id |
| `--help` | Explains every option. | |

Running the script twice is safe. It overwrites its own six files and touches nothing else in the folder, so files you write there yourself (for example `segments.csv`) stay.

### Sizes and run times

Measured on the build laptop (Windows 11, Python 3.12) on 25 Nov 2026:

| Student id | Customers | All six files | Time to write | Time for `--check` |
|---|---|---|---|---|
| `example` | 24,420 | 18.8 MB | 11.2 s | 16 s |
| `ravi02` | 25,020 | 19.3 MB | 11.8 s | 18 s |
| `asha01` | 33,680 | 26.7 MB | 13.7 to 19.1 s | 24 s |

Expect 18 to 29 MB. A slower laptop may take up to about 40 seconds.

## The files and their columns

All files are UTF-8 CSV with a header row and LF line endings. Dates are `YYYY-MM-DD`, a time is `YYYY-MM-DD HH:MM:SS`, amounts use `.` for decimals and never a thousands separator.
Money is in StudyLoop's own currency units, with two decimals.
`customer_id` links every file to `customers.csv`; `plan_id` links `subscriptions.csv` to `plans.csv`.

### `customers.csv`: one row per customer

| Column | Type | Meaning |
|---|---|---|
| `customer_id` | text, key | `C` and six digits, in sign-up order: `C000001` signed up first. |
| `signup_date` | date | The day the customer joined. Every customer starts paying that day. |
| `region` | text | Where the customer lives: `North`, `South`, `East`, `West`, `Central` or `Islands`. |
| `age_band` | text | `18-24`, `25-34`, `35-44`, `45-54`, `55-64` or `65+`. |
| `acquisition_channel` | text | How the customer found StudyLoop: `search`, `social`, `app_store`, `referral` (a friend) or `discount_offer` (a first-month discount). |
| `full_name` | text, personal | Made up. |
| `email` | text, personal | Made up, on the domains `example.com`, `example.org` and `example.net`, which exist only for examples. |
| `phone` | text, personal | Made up. Every number starts with `+999`, which is not a real country code. |

```
customer_id,signup_date,region,age_band,acquisition_channel,full_name,email,phone
C000001,2024-05-01,South,35-44,search,Kai Dummyworth,kai.dummyworth2595@example.com,+999 555 945 6528
C000002,2024-05-01,Central,55-64,search,Noah Sample,noah.sample2912@example.com,+999 555 526 4681
C000003,2024-05-01,West,35-44,social,Noah Notreal,noah.notreal7446@example.org,+999 555 343 0952
C000004,2024-05-01,North,25-34,search,Farah Notreal,farah.notreal2632@example.com,+999 555 756 6091
C000005,2024-05-01,North,18-24,search,Sami Example,sami.example8414@example.com,+999 555 278 6339
```

### `plans.csv`: the three plans

| Column | Type | Meaning |
|---|---|---|
| `plan_id` | text, key | `PL1`, `PL2` or `PL3`. |
| `plan_name` | text | `Basic`, `Standard` or `Premium`. |
| `monthly_price` | decimal | The plan's price for one month in October 2026, the last month of the history. What each customer was charged in each month is in `payments.amount`. |

```
plan_id,plan_name,monthly_price
PL1,Basic,8.99
PL2,Standard,12.99
PL3,Premium,19.99
```

### `subscriptions.csv`: one row per subscription

A customer has one subscription, or more than one if they paused and came back. A customer always stays on the plan they chose.

| Column | Type | Meaning |
|---|---|---|
| `subscription_id` | text, key | `S` and six digits. Rows are in customer order, then start order. |
| `customer_id` | text | The customer. |
| `plan_id` | text | The plan. |
| `start_date` | date | The day the subscription started: the sign-up day, or the day a paused customer came back. |
| `end_date` | date or empty | The day it ended. Empty while it is still running on 31 October 2026. |
| `status` | text | `active`: still running. `cancelled`: the customer chose to leave. `paused`: the customer paused; `end_date` is the day the pause began; if they came back, a new row starts on the day they did. `expired`: StudyLoop ended it because the month's payment could not be collected. |
| `cancel_reason` | text or empty | Only on `cancelled` rows, from the leaving survey: `not_using`, `found_alternative`, `too_expensive`, `technical_problems` or `other`. Empty when the customer skipped the survey. |

```
subscription_id,customer_id,plan_id,start_date,end_date,status,cancel_reason
S000001,C000001,PL2,2024-05-01,2025-07-01,cancelled,not_using
S000002,C000002,PL2,2024-05-01,2024-09-29,cancelled,other
S000003,C000003,PL2,2024-05-01,2026-03-06,cancelled,technical_problems
S000004,C000004,PL1,2024-05-01,2026-08-10,cancelled,not_using
S000005,C000005,PL3,2024-05-01,2024-10-15,cancelled,too_expensive
```

### `usage_monthly.csv`: one row per customer per month subscribed

A row exists for every month in which the customer had a running (not paused) subscription on at least one day. A month with no use has a row with `0` sessions.

| Column | Type | Meaning |
|---|---|---|
| `customer_id` | text | The customer. With `month`, the key. |
| `month` | date | The first day of the month, for example `2025-03-01` for March 2025. |
| `sessions` | whole number | How many times the customer opened a lesson that month. |
| `minutes` | whole number | Minutes spent in lessons that month. |

```
customer_id,month,sessions,minutes
C000001,2024-05-01,1,14
C000002,2024-05-01,7,73
C000003,2024-05-01,9,259
C000004,2024-05-01,5,104
C000005,2024-05-01,5,48
```

### `tickets.csv`: one row per support ticket

| Column | Type | Meaning |
|---|---|---|
| `ticket_id` | text, key | `T` and six digits, in the order the tickets were opened. |
| `customer_id` | text | The customer who opened it. |
| `opened_at` | date and time | When it was opened. |
| `category` | text | `billing`, `login`, `content`, `video_playback`, `downloads`, `sync` or `other`. |
| `resolved_hours` | decimal or empty | Hours from opening to the answer that solved it. Empty when it was still open at the end of 31 October 2026. |

```
ticket_id,customer_id,opened_at,category,resolved_hours
T000001,C000005,2024-05-07 10:20:26,downloads,63.2
T000002,C000053,2024-05-08 07:35:57,downloads,49.8
T000003,C000027,2024-05-08 20:08:44,other,7.7
T000004,C000096,2024-05-09 15:01:34,downloads,73.0
T000005,C000174,2024-05-09 18:22:54,billing,5.3
```

### `payments.csv`: one row per customer per month billed

StudyLoop bills each running subscription once a month: when it starts, then on the first days of each later month.
A customer who cancels during a month has already paid for that month.

| Column | Type | Meaning |
|---|---|---|
| `payment_id` | text, key | `P` and seven digits, in month order. |
| `customer_id` | text | The customer. |
| `month` | date | The first day of the month billed. |
| `amount` | decimal | The amount charged for that month. |
| `status` | text | `paid`: collected at the first try. `retried`: the first try failed and a second try a few days later collected it. `failed`: nothing was collected (the subscription then ends as `expired`). Only `paid` and `retried` rows are money StudyLoop received. |

```
payment_id,customer_id,month,amount,status
P0000001,C000001,2024-05-01,12.99,paid
P0000002,C000002,2024-05-01,12.99,paid
P0000003,C000003,2024-05-01,12.99,paid
P0000004,C000004,2024-05-01,7.99,paid
P0000005,C000005,2024-05-01,19.99,paid
```

## Look at it in DuckDB

```bash
cd ~/pbi-data/churnwatch
duckdb -markdown -c "SELECT status, count(*) AS subscriptions FROM 'subscriptions.csv' GROUP BY status ORDER BY status;"
```

You see four rows: `active`, `cancelled`, `expired` and `paused`, with your own counts.

## Run the tests

From the kit folder:

```bash
cd ~/pbi-kit
uv run --no-project --with pytest python -m pytest data/churnwatch -q
```

They make a few small data sets (a few thousand customers each) and take about 20 seconds. The last line says `8 passed`.

## Licence

The data is synthetic: the script makes it up from your student id, and nothing comes from a real company or a real person.
The script, the data it makes and this README are MIT-licensed with the rest of the kit (see the kit's `LICENSE`).
