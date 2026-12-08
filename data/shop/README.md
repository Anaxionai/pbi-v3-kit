# Shop web events (ShopQuery, P2)

`make_events.py` makes `web_events.csv`: two years of browsing on the website of the shop in Online Retail II. Each row is one thing a visitor did: looked at a product, put it in the cart, started the checkout, added payment details or bought.

Online Retail II tells you what the shop's customers ordered. This file tells you how people got there. In P2 you load both into DuckDB, test the data with SQL and build the checkout funnel.

- **The events are synthetic.** The script makes them up from your student id, so your file is not the same as anyone else's. They are not real people's behaviour and hold no personal data.
- **The customers and orders are real.** Logged-in visitors carry a `customer_id` with the same numbering as `Customer ID` in Online Retail II (anonymous numbers the publisher already used), and a web purchase happens on a day when that customer placed an order.
- **Licence.** The script and the data it makes are MIT, like the rest of the kit. Online Retail II: Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D, CC BY 4.0. Credit both in your README.

## Files in this folder

| File | What it is |
|---|---|
| `make_events.py` | The generator. It uses only the Python standard library, so there is nothing to install. |
| `test_make_events.py` | Tests for the generator (`pytest`), on a small made-up orders file. |
| `README.md` | This page. |

## Make your file

You need the orders file first. If `~/pbi-data/retail/online_retail_II.csv` (the map's download) is missing, download it (about 3 minutes):

```bash
uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail
```

Then make your web events. Put your GitHub username in lower case after `--student`:

```bash
uv run ~/pbi-kit/data/shop/make_events.py --student <your-id>
```

It takes about a minute. When it works you see five lines like these (your numbers differ):

```text
Reading C:/Users/<you>/pbi-data/retail/online_retail_II.csv ...
  1,067,371 order lines, 5,852 customers, 4,877 products (12.2 s)
Writing C:/Users/<you>/pbi-data/shopquery/web_events.csv for student <your-id> ...
Wrote C:/Users/<you>/pbi-data/shopquery/web_events.csv: 1,401,554 rows, 121.1 MB in 55.3 s
Check: header OK, 1,401,554 rows read back. For the full check add --check.
```

The same `--student` always gives exactly the same file, on any computer. Your mentor makes your file again to check your answers. Running the script twice is safe: it overwrites `web_events.csv` and touches nothing else.

To check a file you made earlier (for example after a crash, or if you are not sure you used the right id):

```bash
uv run ~/pbi-kit/data/shop/make_events.py --student <your-id> --check
```

It compares every row with what your id makes and prints `OK`, or the first problem and what to do. It takes about as long as making the file.

## Options

| Option | Meaning | Default |
|---|---|---|
| `--student <your-id>` | Your GitHub username in lower case. Capital letters count as small ones. | (required) |
| `--out <folder>` | The folder to write `web_events.csv` into. It is created if it is missing. | `~/pbi-data/shopquery` |
| `--retail <file>` | The Online Retail II CSV from `get_retail.py`. If it is missing, the script says how to get it and stops. | `~/pbi-data/retail/online_retail_II.csv` |
| `--check` | Write nothing. Re-read `web_events.csv` in `--out` and compare every row with what your id makes. Prints `OK` or the first problem. | off |
| `--rows <number>` | About how many rows to make, from 5,000 to 3,000,000. A smaller file is quicker to try things on. Use the same number with `--check`. Your briefs use the default. | `1400000` |
| `--sample <file>` | Write only the first 200 rows to that file (for an example); `web_events.csv` is not written. | off |
| `--help` | Show the options. | |

## The file: `web_events.csv`

UTF-8, comma separated, one header row, LF line endings, one row per event, sorted by `event_time`. About 1.4 million rows and 120 MB with the default `--rows`.

| Column | Type | Meaning | Example |
|---|---|---|---|
| `event_id` | whole number | The number the website's tracking system gave the event. | `17048699` |
| `session_id` | whole number | The visit the event belongs to. A session is one visitor's events with no pause longer than 30 minutes: after 30 minutes without an event, the next event starts a new session. | `3848157` |
| `customer_id` | whole number, or empty | The logged-in customer's account number (the numbering of `Customer ID` in Online Retail II). Empty for a visitor who is not logged in. | `13085` |
| `event_time` | timestamp, to the second | When the event happened, in **UTC**, written as ISO 8601 without a time zone (`YYYY-MM-DDTHH:MM:SS`). From 1 Dec 2009 to 9 Dec 2011. | `2010-03-04T10:22:31` |
| `event_name` | text | What the visitor did, one of the five funnel steps below. | `add_to_cart` |
| `stock_code` | text, or empty | The product (the same `StockCode` as in Online Retail II) for `view_item` and `add_to_cart`. Empty for `begin_checkout`, `add_payment_info` and `purchase`, which are about the whole cart. | `85123A` |
| `device` | text | `desktop`, `mobile` or `tablet`. The same for every event of a session. | `mobile` |
| `country` | text | Where the visitor was, with the country names of Online Retail II. | `United Kingdom` |
| `traffic_source` | text | How the visitor came to the website: `direct`, `organic`, `paid_search`, `email`, `social` or `referral`. The same for every event of a session. | `email` |

### The funnel steps

Every session starts with at least one `view_item`. A session can then go on, in this order:

1. `view_item`: looked at a product page;
2. `add_to_cart`: put a product in the cart (always after viewing that product);
3. `begin_checkout`: opened the checkout;
4. `add_payment_info`: entered payment details;
5. `purchase`: placed the order.

A session that reaches a step has done every step before it. A session can view and add several products, so count **sessions**, not rows, when you build a funnel.

### Times: UTC here, UK time in the orders

`event_time` is UTC. `InvoiceDate` in Online Retail II is the shop's own clock, UK time, which is one hour ahead of UTC in summer (British Summer Time, from the last Sunday of March to the last Sunday of October). A purchase at 10:15 UK time in July is `09:15:xx` here. The shop's orders were placed in the daytime, so the **date** of a purchase is always the date of the matching order: join on the customer and the date, not on the exact time.

The column has no `Z` at the end on purpose: DuckDB then reads it as a plain `TIMESTAMP` and shows it as written. With a `Z` it would read a `TIMESTAMP WITH TIME ZONE` and show it in your laptop's time zone (5 hours 30 minutes later in India), which moves events across midnight.

### Purchases and orders

A logged-in `purchase` stands for that customer's orders on that day in Online Retail II. The products the session put in the cart come from those orders (at most eight of them). An anonymous `purchase` stands for an order without a `Customer ID`. Not every order came through the website: many came by phone or email, so there are fewer purchases than orders.

## Load it into DuckDB

```bash
duckdb ~/pbi-data/shopquery/shop.duckdb
```

```sql
CREATE OR REPLACE TABLE web_events AS
SELECT event_id, session_id, customer_id, event_time, event_name,
       stock_code, device, country, traffic_source
FROM read_csv('~/pbi-data/shopquery/web_events.csv');
DESCRIBE web_events;
```

The nine columns are named, as in the table above: a table that later queries read never takes `SELECT *`, so a new column in the file cannot change it (use `SELECT *` only to look around). This took about 2 seconds on the build laptop. `DESCRIBE` shows `event_id`, `session_id` and `customer_id` as `BIGINT`, `event_time` as `TIMESTAMP` and the other five columns as `VARCHAR`. `customer_id` is `NULL` where the CSV is empty.

## Example: the first 5 rows (made with `--student example`)

```text
event_id,session_id,customer_id,event_time,event_name,stock_code,device,country,traffic_source
16728630,3817931,,2009-12-01T00:03:31,view_item,17129F,mobile,United Kingdom,email
16728631,3817931,,2009-12-01T00:04:37,view_item,23302,mobile,United Kingdom,email
16728632,3817931,,2009-12-01T00:05:10,view_item,22494,mobile,United Kingdom,email
16728633,3817931,,2009-12-01T00:06:41,add_to_cart,22494,mobile,United Kingdom,email
16728634,3817931,,2009-12-01T00:06:46,view_item,22028,mobile,United Kingdom,email
```

## Measured on the build laptop (25 Nov 2026)

Windows 11, 16 logical cores, other work running at the same time; an 8 GB laptop is slower. `uv run` chose Python 3.15; Python 3.12 gives the byte-identical file.

| Student id | Rows | Sessions | Size | Time to make | Time for `--check` |
|---|---|---|---|---|---|
| `asha01` | 1,401,554 | 428,882 | 121.1 MB | 58 s | 86 s |
| `ravi02` | 1,401,880 | 366,607 | 120.8 MB | 65 s | 67 s |

Reading Online Retail II is about 12 seconds of each run. The script uses about 300 MB of memory at most (296 MB measured, for making the file and for `--check`), so it runs on an 8 GB laptop.

## If something goes wrong

- **`The orders file is missing`**: run `get_retail.py` as above, or point `--retail` at your copy.
- **`PROBLEM: The file has Windows line endings`**: the file was opened and saved in another program (for example Excel). Run the script again.
- **`PROBLEM: Line … is not what the generator makes`**: the file was made with another `--student` or `--rows`, or edited. Run the script again with your own id.
- **The run stops with `MemoryError`**: close Excel and your browser and try again, or ask your mentor.
