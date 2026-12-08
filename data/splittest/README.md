# SplitTest data (P8)

SplitTest asks one question: did the new checkout page really work? Week 1 is statistics practice on a year of shop orders. Week 2 is one A/B test from start to finish.

This folder holds the script that makes **your own** data. The data is **synthetic**: the script makes it up from your id, and no row comes from a real shop or a real person. The script and this README are MIT-licensed with the rest of the kit.

| File | What it is |
|---|---|
| `make_experiment.py` | The generator. It uses only the Python standard library, so there is nothing to install |
| `test_make_experiment.py` | Tests for the generator (`pytest`) |

## Make your data

In Git Bash:

```bash
uv run ~/pbi-kit/data/splittest/make_experiment.py --student <your-id>
```

`<your-id>` is your GitHub username in lower case. The same id always gives exactly the same files, on any computer, so your mentor can make your files again to check your numbers. Another student's id gives other numbers: your answers are your own.

The script writes five CSV files into `~/pbi-data/splittest/` (Git Bash `~` is `C:\Users\<you>`). Your repository holds your code, never these files. You see something like this (your numbers differ):

```text
SplitTest data for student <your-id>, written to C:\Users\<you>\pbi-data\splittest
  users.csv          46,453 rows    2.0 MB
  assignments.csv    46,453 rows    1.4 MB
  orders.csv          5,917 rows    299 KB
  events.csv         82,275 rows    3.8 MB
  shop_orders.csv    16,704 rows    1.0 MB
Check: OK (row counts, keys and totals)
Took 8.3 s
```

`Check: OK` means the script read the files back and found the right row counts, keys and totals. Running the script again overwrites these five files and nothing else.

### Options

| Option | Meaning | Default |
|---|---|---|
| `--student <your-id>` | Your id (GitHub username). Capital letters and spaces around it do not matter | (required) |
| `--out <folder>` | The folder for the five files. It is made if it is missing | `~/pbi-data/splittest` |
| `--check` | Write nothing: read the files in `--out` and compare them with a fresh run for your id. Prints `OK` or the first problem | off |
| `--users <n>` | How many users reach the checkout, at least 1,000. Leave it out for the full experiment | 40,000 to 80,000, set by your id |
| `--shop-orders <n>` | How many week-1 shop orders, at least 500. Leave it out for the full year | 12,000 to 18,000, set by your id |
| `--help` | Every option in plain words | |

Use `--users` and `--shop-orders` only for a quick practice set: the numbers your tasks ask for come from the full run. If you used them, pass the same values to `--check`.

### Sizes and run times

Measured on a Windows 11 laptop with `uv run`, for the smallest and the largest of three ids tried (the third is the example above). The number of users is set by your id, so your sizes fall somewhere in this range:

| File | Smallest id tried (41,234 users) | Largest id tried (76,603 users) |
|---|---|---|
| `users.csv` | 41,234 rows, 1.8 MB | 76,603 rows, 3.3 MB |
| `assignments.csv` | 41,234 rows, 1.2 MB | 76,603 rows, 2.3 MB |
| `orders.csv` | 5,543 rows, 280 KB | 9,342 rows, 471 KB |
| `events.csv` | 73,565 rows, 3.4 MB | 135,388 rows, 6.2 MB |
| `shop_orders.csv` | 14,180 rows, 862 KB | 12,143 rows, 739 KB |
| All five | 7.5 MB | 13.0 MB |
| Run time | 6.0 s | 12.3 s |

The full experiment has 40,000 to 80,000 users, so expect up to about 14 MB and 15 seconds. At most it used 169 MB of memory (76,603 users), which is fine on an 8 GB laptop.

## Week 1: `shop_orders.csv`

One year of orders, 1 October 2025 to 30 September 2026, from the shop's two stores. One row per order.

| Column | Type | Meaning | Example |
|---|---|---|---|
| `order_id` | text | Order number, unique | `S215342` |
| `store` | text | `City Centre` or `Lakeside` | `Lakeside` |
| `segment` | text | Customer type: `new`, `regular` or `business` | `regular` |
| `channel` | text | `online` (ordered on the website, delivered) or `in_store` (bought at the counter) | `online` |
| `order_value` | decimal | Rupees, 2 decimals | `1249.50` |
| `ordered_at` | timestamp | When the order was placed, India time, `YYYY-MM-DD HH:MM:SS` | `2025-10-01 19:42:07` |

The stores open 10:00 to 21:00; online orders come at any hour.

## Week 2: the checkout experiment

The shop built a new checkout page (**B**) and tested it against the old one (**A**) for three weeks: Monday 5 October to Sunday 25 October 2026. The test tool puts every user who reaches the checkout on A or B at random, half and half, and keeps the user on that page for the whole test. Refunds and support contacts were followed for 7 more days, to 1 November 2026.

What the team agreed **before** the test started:

- **Primary metric: conversion**, the share of users in the test who placed at least one order.
- **Baseline:** in the three months before the test, **12%** of users who reached the checkout placed an order.
- **Minimum effect worth shipping:** **1 percentage point** (from 12% to 13%). A smaller lift does not pay for the change.
- **Test settings:** a two-sided test at a 5% significance level, 80% power, users split 50/50.
- **Guardrail metrics** (must not get worse): refunded orders per order, the share of users who contact support, and checkout page load time.
- **Segments to look at:** device (`mobile`, `desktop`, `tablet`) and new versus returning users. Only these two, agreed in advance.

### `users.csv`: everyone in the test

One row per user who reached the checkout during the test.

| Column | Type | Meaning | Example |
|---|---|---|---|
| `user_id` | text | User id, unique | `U482913` |
| `signup_date` | date | The day the user created an account, `YYYY-MM-DD` | `2025-03-14` |
| `device` | text | `mobile`, `desktop` or `tablet` | `mobile` |
| `country_region` | text | Where in the country: `North`, `South`, `East`, `West` or `Central` | `South` |
| `is_returning` | boolean | `true` if the user had bought from the shop before the test, `false` for a new user | `true` |
| `last_month_spend` | decimal | Rupees the user spent in September 2026, 2 decimals; `0.00` for new users | `1530.25` |

### `assignments.csv`: who saw which page

One row per user.

| Column | Type | Meaning | Example |
|---|---|---|---|
| `user_id` | text | The user (key to `users.csv`) | `U482913` |
| `variant` | text | `A` (old checkout) or `B` (new checkout) | `B` |
| `assigned_at` | timestamp | The moment the user first reached the checkout and was put on A or B, India time | `2026-10-05 20:14:51` |

### `orders.csv`: orders placed during the test

One row per order. A user can place more than one order; most place none.

| Column | Type | Meaning | Example |
|---|---|---|---|
| `order_id` | text | Order number, unique | `O2034417` |
| `user_id` | text | Who ordered (key to `users.csv`) | `U482913` |
| `ordered_at` | timestamp | When the order was placed, India time | `2026-10-05 20:31:09` |
| `order_value` | decimal | Rupees, 2 decimals | `1104.62` |
| `refunded` | boolean | `true` if the order was refunded within 7 days | `false` |

### `events.csv`: what each user did

One row per event, in time order.

| Column | Type | Meaning | Example |
|---|---|---|---|
| `user_id` | text | Who (key to `users.csv`) | `U482913` |
| `event_time` | timestamp | When, India time | `2026-10-05 20:14:51` |
| `event_name` | text | `checkout_view` (the user opened the checkout page), `purchase` (placed an order), `refund` (an order was refunded), `support_contact` (the user contacted support) | `checkout_view` |
| `page_load_ms` | whole number | For `checkout_view` only: how long the page took to load, in milliseconds. Empty on every other event | `1384` |

How the files fit together:

- `users`, `assignments` and `events` all hold every user: join them on `user_id`.
- Every order has one `purchase` event at the same time as `ordered_at`, and every refunded order has one `refund` event later.
- A user's first `checkout_view` is at `assigned_at`. Users can come back, so many have several views.
- Purchases happen during the test (a few land in the first minutes of 26 October, from a visit that started before midnight). Refunds and support contacts can come up to 7 days later.

## Example rows

The first 5 rows of each file for `--student example` (your rows differ):

`shop_orders.csv`

```text
order_id,store,segment,channel,order_value,ordered_at
S378310,City Centre,regular,online,998.07,2025-10-01 00:47:24
S378311,City Centre,regular,online,923.70,2025-10-01 07:55:21
S378312,Lakeside,new,online,1092.17,2025-10-01 08:03:26
S378313,City Centre,regular,online,1136.81,2025-10-01 08:43:22
S378314,City Centre,regular,online,939.88,2025-10-01 09:44:09
```

`users.csv` (sorted by `user_id`)

```text
user_id,signup_date,device,country_region,is_returning,last_month_spend
U100013,2026-10-22,desktop,West,false,0.00
U100036,2024-08-23,mobile,North,true,3461.42
U100047,2026-10-20,tablet,West,false,0.00
U100070,2025-04-02,mobile,East,true,351.48
U100093,2026-10-04,mobile,East,false,0.00
```

`assignments.csv` (sorted by `assigned_at`)

```text
user_id,variant,assigned_at
U533045,A,2026-10-05 00:00:32
U852475,A,2026-10-05 00:01:48
U575502,B,2026-10-05 00:02:54
U683332,A,2026-10-05 00:03:32
U711519,A,2026-10-05 00:04:28
```

`orders.csv` (sorted by `ordered_at`)

```text
order_id,user_id,ordered_at,order_value,refunded
O2139244,U652157,2026-10-05 00:22:46,548.24,false
O2139245,U571692,2026-10-05 00:44:13,1359.20,false
O2139246,U391644,2026-10-05 00:46:01,1221.13,false
O2139247,U192421,2026-10-05 00:54:27,1355.03,false
O2139248,U818893,2026-10-05 01:06:35,669.60,false
```

`events.csv` (sorted by `event_time`)

```text
user_id,event_time,event_name,page_load_ms
U533045,2026-10-05 00:00:32,checkout_view,1354
U852475,2026-10-05 00:01:48,checkout_view,1263
U575502,2026-10-05 00:02:54,checkout_view,1288
U683332,2026-10-05 00:03:32,checkout_view,1078
U711519,2026-10-05 00:04:28,checkout_view,2478
```

## Reading the files

pandas:

```python
import pandas as pd
from pathlib import Path

folder = Path.home() / "pbi-data" / "splittest"
users = pd.read_csv(folder / "users.csv", parse_dates=["signup_date"])
assignments = pd.read_csv(folder / "assignments.csv", parse_dates=["assigned_at"])
orders = pd.read_csv(folder / "orders.csv", parse_dates=["ordered_at"])
events = pd.read_csv(folder / "events.csv", parse_dates=["event_time"])
shop = pd.read_csv(folder / "shop_orders.csv", parse_dates=["ordered_at"])
```

pandas reads `true` and `false` as booleans. In `events`, `page_load_ms` is read as a decimal column, because it is empty on events that are not page views.

DuckDB:

```bash
duckdb -markdown -c "SELECT variant, COUNT(*) AS users FROM read_csv('~/pbi-data/splittest/assignments.csv') GROUP BY variant ORDER BY variant"
```

## Check your files

```bash
uv run ~/pbi-kit/data/splittest/make_experiment.py --student <your-id> --check
```

It prints `OK`, or the first problem it finds, for example `Problem: orders.csv: 9341 rows, expected 9342` after a row was deleted by accident. To repair the files, run the script again without `--check`.

## Run the tests

From the kit folder:

```bash
cd ~/pbi-kit
uv run --no-project --with pytest python -m pytest data/splittest -q
```
