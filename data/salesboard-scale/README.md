# SalesBoard at scale (P13)

This folder makes a big copy of the SalesBoard star for P13: up to 10 million sales lines
as Parquet files, the column format Power BI reads fastest from a folder. You use it to
measure how big a Power BI model gets and to make it smaller and faster.

The data is **synthetic**: the customers, invoices and lines are made up by the script.
The products, their prices, the countries and the seasons are taken from Online Retail II,
so the shop looks and behaves like the one you modelled in P3 to P11, only about ten times
bigger and with many more customers. Each student makes their own copy from their student
id, so your numbers are not the same as anyone else's.

| File | What it is |
|---|---|
| `make_scale.py` | The generator. It uses DuckDB (installed by `uv run` for you) and nothing else. |
| `test_make_scale.py` | Tests for the generator (`pytest`), on a run of 20,000 lines. |

## Before you start

- You need `online_retail_II.csv` in `~/pbi-data/retail/` (the map's download, also read in P2 and P3). If it is not there, make it again (about 3 minutes):
  ```bash
  uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail
  ```
- Free disk space: about 800 MB for 10 million lines, about 160 MB for 2 million.
- Close Excel and Power BI Desktop while the script runs.

## Make your files

Run this in Git Bash, with your own id (your GitHub username in lower case).

On a laptop with 16 GB of memory or more (10 million lines):

```bash
uv run ~/pbi-kit/data/salesboard-scale/make_scale.py --student <your-id>
```

On a laptop with 8 GB of memory (2 million lines):

```bash
uv run ~/pbi-kit/data/salesboard-scale/make_scale.py --student <your-id> --profile 8gb
```

What you see when it works (2 million lines; your numbers differ):

```text
Making 2,000,000 sales lines for asha01 in C:/Users/you/pbi-data/salesboard-scale
  fact part 1 of 2 written
  fact part 2 of 2 written
Wrote dim_date.parquet: 1,095 rows, 0.0 MB
Wrote dim_product.parquet: 4,706 rows, 0.1 MB
Wrote dim_customer.parquet: 50,001 rows, 0.4 MB
Wrote fact_sales/part-000.parquet: 1,000,000 rows, 75.3 MB
Wrote fact_sales/part-001.parquet: 1,000,000 rows, 75.2 MB
Total 151.1 MB in 39 seconds
OK: 2,000,000 lines in 2 files, 98,891 invoices, total quantity 14,263,633, total amount 25,473,539.22
Finished in 42 seconds, peak memory 1.23 GB
```

The `OK:` line is the check (below). Write down the **total amount**: every change you make
to the model in P13 must give the same total.

The same id always gives exactly the same files, byte for byte, on any computer. Your
mentor can make your files again to check your numbers.

## Options

| Option | Meaning | Default |
|---|---|---|
| `--student <id>` | Your GitHub username in lower case. Capital and small letters count as the same. | (required) |
| `--rows <n>` | How many sales lines to make (at least 1,000). | `10000000` |
| `--profile 8gb` | Make 2,000,000 lines, for a laptop with 8 GB of memory. Give `--rows` or `--profile`, not both. | (none) |
| `--out <folder>` | Where to write the files. Created if missing. | `~/pbi-data/salesboard-scale` |
| `--source <file>` | Your `online_retail_II.csv`. | `~/pbi-data/retail/online_retail_II.csv` |
| `--check` | Make nothing: re-read the files in `--out` and check them. Give the same `--rows` or `--profile` you made them with. | off |
| `--help` | Show every option. | |

Running it again overwrites its own files. It deletes only old `fact_sales/part-*.parquet`
files in the output folder (so a 2-million-line run after a 10-million-line run leaves no
extra parts behind) and never deletes a folder.

## Check your files

```bash
uv run ~/pbi-kit/data/salesboard-scale/make_scale.py --student <your-id> --check
uv run ~/pbi-kit/data/salesboard-scale/make_scale.py --student <your-id> --profile 8gb --check
```

It checks that every file has the expected columns, that `fact_sales` has the expected number
of lines, that every key in `fact_sales` is in its dimension (`product_key`, `customer_key`,
`date_key` and `ship_date_key`), that the dimension keys are unique, that each invoice's lines
are numbered 1, 2, 3 and so on, and that `sold_at` falls on the day of `date_key`. It prints
`OK:` with the lines, files, invoices, total quantity and total amount, or `Problem:` and the
first thing that is wrong. A 10-million-line check takes about 5 seconds.

## The files

All files are Parquet (Snappy compression, row groups of 262,144 rows). Dates are dates,
times are timestamps without a time zone, money is in pounds sterling with `.` as the decimal point.

```text
~/pbi-data/salesboard-scale/
  fact_sales/part-000.parquet ... part-009.parquet   one file per 1,000,000 lines (2 files with --profile 8gb)
  dim_date.parquet
  dim_product.parquet
  dim_customer.parquet
```

In Power BI Desktop, read the four tables from the Parquet files: one file each for the three
dimensions, and the whole `fact_sales` folder for the facts (all parts have the same columns).

### `fact_sales/part-*.parquet`: one row per invoice line

| Column | Type | Meaning |
|---|---|---|
| `invoice_no` | text | The invoice number. Cancellations start with `C`, as in Online Retail II. |
| `line_no` | whole number | The line's number inside its invoice: 1, 2, 3 and so on. |
| `line_guid` | text | A unique id for the line (36 characters, `8-4-4-4-12` hexadecimal). |
| `sold_at` | timestamp | The date and time the line was scanned at the till, to the second. |
| `date_key` | whole number | The invoice day as `yyyymmdd`; joins `dim_date`. |
| `ship_date_key` | whole number | The day the order was shipped as `yyyymmdd`; joins `dim_date` (a second date). |
| `product_key` | whole number | Joins `dim_product`. |
| `customer_key` | whole number | Joins `dim_customer`. `-1` means the sale has no known customer. |
| `stock_code` | text | The product's stock code. |
| `description` | text | The product's name. |
| `category` | text | The product's category. |
| `country` | text | The customer's country (`Unknown` when there is no customer). |
| `region` | text | The customer's region. |
| `quantity` | whole number | Items on the line. Below zero on a cancellation. |
| `unit_price` | decimal number | The price of one item in pounds, stored with six decimal places. |
| `amount` | decimal number | The value of the line in pounds, stored with six decimal places. Below zero on a cancellation. |
| `is_cancellation` | true/false | True when the invoice is a cancellation. |
| `line_note` | text | The warehouse's note on the line. Empty on about half the lines. |

Example (the first 5 lines of `asha01`'s 10-million-line run; `line_note` shortened):

| invoice_no | line_no | line_guid | sold_at | date_key | ship_date_key | product_key | customer_key | stock_code | description | category | country | region | quantity | unit_price | amount | is_cancellation | line_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2000001 | 1 | da931e57-ed7b-5dc2-aad4-d2a7ed2229a6 | 2009-12-01 15:57:31 | 20091201 | 20091203 | 1666 | 121507 | 22457 | NATURAL SLATE HEART CHALKBOARD | Paper and cards | United Kingdom | United Kingdom | 6 | 2.777719 | 16.678001 | false | Picked at bay 36, packed by team 18, sent with Hermes standard parcel. Part of a repeat order, … |
| 2000001 | 2 | 08220cfb-48ae-605d-8641-42615b54995f | 2009-12-01 15:57:38 | 20091201 | 20091203 | 2301 | 121507 | 23119 | PACK OF 6 LARGE FRUIT STRAWS | Kitchen and dining | United Kingdom | United Kingdom | 4 | 0.58011 | 2.322856 | false | |
| 2000001 | 3 | 54900388-85ae-b352-84a0-4fe12e8045be | 2009-12-01 15:57:48 | 20091201 | 20091203 | 3430 | 121507 | 82482 | WOODEN PICTURE FRAME WHITE FINISH | Home decor | United Kingdom | United Kingdom | 6 | 2.403205 | 14.39816 | false | |
| 2000001 | 4 | c7792060-adb5-e2f8-3dd1-5086264a08dc | 2009-12-01 15:57:50 | 20091201 | 20091203 | 1734 | 121507 | 22531 | MAGIC DRAWING SLATE CIRCUS PARADE | Gifts and other | United Kingdom | United Kingdom | 24 | 0.39803 | 9.600277 | false | |
| 2000001 | 5 | 13e8bc82-af87-cc81-dba5-7576ebb0ded0 | 2009-12-01 15:57:58 | 20091201 | 20091203 | 4282 | 121507 | 85227 | SET OF 6 3D KIT CARDS FOR KIDS | Paper and cards | United Kingdom | United Kingdom | 1 | 0.804257 | 0.800678 | false | |

Sales run from 1 December 2009 to 9 December 2011, on the days Online Retail II traded,
with its busy autumns and quiet Januaries. The invoice numbers go up with time.
Shipping takes 2 days in the United Kingdom (and for unknown customers), 4 days in Europe
and 7 days elsewhere.

### `dim_date.parquet`: one row per day of 2009, 2010 and 2011 (1,095 rows)

| Column | Type | Meaning |
|---|---|---|
| `date_key` | whole number | The day as `yyyymmdd`, for example `20101227`. |
| `full_date` | date | The day. |
| `year` | whole number | Calendar year. |
| `month` | whole number | 1 to 12 (sort `month_name` by this). |
| `month_name` | text | `January` to `December`. |
| `quarter` | whole number | Calendar quarter, 1 to 4. |
| `fiscal_year` | whole number | The fiscal year runs from April to March and is named by the year it ends: 1 April 2010 to 31 March 2011 is `2011`. |
| `fiscal_month` | whole number | 1 = April, 12 = March. |
| `is_holiday` | true/false | True on a bank holiday in England and Wales. |

Example:

| date_key | full_date | year | month | month_name | quarter | fiscal_year | fiscal_month | is_holiday |
|---|---|---|---|---|---|---|---|---|
| 20101224 | 2010-12-24 | 2010 | 12 | December | 4 | 2011 | 9 | false |
| 20101225 | 2010-12-25 | 2010 | 12 | December | 4 | 2011 | 9 | false |
| 20101226 | 2010-12-26 | 2010 | 12 | December | 4 | 2011 | 9 | false |
| 20101227 | 2010-12-27 | 2010 | 12 | December | 4 | 2011 | 9 | true |
| 20101228 | 2010-12-28 | 2010 | 12 | December | 4 | 2011 | 9 | true |

(Christmas Day 2010 was a Saturday, so the bank holidays moved to 27 and 28 December.)

### `dim_product.parquet`: one row per product (4,706 rows)

| Column | Type | Meaning |
|---|---|---|
| `product_key` | whole number | The key; numbered in stock-code order. |
| `stock_code` | text | The stock code from Online Retail II. |
| `description` | text | The product's most common name in Online Retail II. |
| `category` | text | One of 11 categories, chosen from words in the name (the same rules as the kit's `data/salesdesk` lookups). |

Example:

| product_key | stock_code | description | category |
|---|---|---|---|
| 1666 | 22457 | NATURAL SLATE HEART CHALKBOARD | Paper and cards |
| 1734 | 22531 | MAGIC DRAWING SLATE CIRCUS PARADE | Gifts and other |
| 2301 | 23119 | PACK OF 6 LARGE FRUIT STRAWS | Kitchen and dining |
| 3430 | 82482 | WOODEN PICTURE FRAME WHITE FINISH | Home decor |
| 4282 | 85227 | SET OF 6 3D KIT CARDS FOR KIDS | Paper and cards |

### `dim_customer.parquet`: one row per customer, plus the unknown customer

250,001 rows for 10 million lines (one customer per 40 lines, plus `-1`); 50,001 with `--profile 8gb`.

| Column | Type | Meaning |
|---|---|---|
| `customer_key` | whole number | The key. `-1` is the unknown customer: sales with no customer use it. |
| `customer_id` | whole number | The shop's customer number (`-1` for the unknown customer). |
| `country` | text | The customer's country, spelled as in Online Retail II (`EIRE`, `USA`, `RSA`). |
| `region` | text | `United Kingdom`, `Europe`, `Asia Pacific`, `Middle East`, `Americas`, `Africa` or `Unknown`. |
| `valid_from` | date | The first day this row is valid (every row: 2009-12-01). |
| `valid_to` | date | The last day this row is valid (every row: 9999-12-31). |
| `is_current` | true/false | True for the current row (every row: one row per customer, no history). |

Example:

| customer_key | customer_id | country | region | valid_from | valid_to | is_current |
|---|---|---|---|---|---|---|
| -1 | -1 | Unknown | Unknown | 2009-12-01 | 9999-12-31 | true |
| 1 | 100001 | United Kingdom | United Kingdom | 2009-12-01 | 9999-12-31 | true |
| 2 | 100002 | United Kingdom | United Kingdom | 2009-12-01 | 9999-12-31 | true |
| 3 | 100003 | Germany | Europe | 2009-12-01 | 9999-12-31 | true |
| 4 | 100004 | United Kingdom | United Kingdom | 2009-12-01 | 9999-12-31 | true |

## Measured sizes and times

Measured on 25 Nov 2026 on the course team's Windows 11 laptop (16 logical cores, 32 GB,
SSD), with the DuckDB version in the script's header. "Peak memory" is printed by the
script itself (the most memory its process used).

| Run | Lines | Files on disk | Time | Peak memory |
|---|---|---|---|---|
| `--student asha01` | 10,000,000 | 756.3 MB (10 fact files of 75.4 MB) | 146 and 162 seconds (two runs) | 1.23 to 1.24 GB |
| `--student ravi02` | 10,000,000 | 756.4 MB | 106 seconds | 1.24 GB |
| `--student asha01 --profile 8gb` | 2,000,000 | 151.5 MB (2 fact files of 75.5 MB) | 28 to 36 seconds (four runs) | 1.11 GB |
| `--student ravi02 --profile 8gb` | 2,000,000 | 151.5 MB | 30 seconds | 1.12 GB |

Other build jobs shared the laptop, so times vary by about a third from run to run. The same
run limited to 4 processor threads took the same time and wrote the same bytes.
The script caps DuckDB at 2 GB of memory; on a slower laptop expect up to about three times
these times. The model Power BI builds from these files is bigger than the files: measuring
that is the first P13 task.

## Run the tests

From the kit folder (`~/pbi-kit`), about one minute:

```bash
uv run --no-project --with pytest python -m pytest data/salesboard-scale
```

They need `online_retail_II.csv` in its default place, or its path in the `PBI_RETAIL_CSV`
environment variable; without it they are skipped.

## Licence

The script and this README are MIT, with the rest of the kit. The generated files are
synthetic. Their products, prices, countries and seasons come from: Chen, D. (2012).
Online Retail II [Dataset]. UCI Machine Learning Repository.
https://doi.org/10.24432/C5CG6D. Licence: CC BY 4.0.
