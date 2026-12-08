# Online Retail II: the shop's sales data

Two years of real sales from one online shop. Most of the course works on them:

| Where | How |
|---|---|
| Launchpad (weeks 1 and 2) | The small sheets in [`../sheets/`](../sheets/README.md) are cut from this data |
| The map (weeks 3 and 4) | You download the whole file with `get_retail.py` and profile it |
| P1 SalesDesk | [`../salesdesk/make_exports.py`](../salesdesk/README.md) cuts your own messy monthly exports from it |
| P2 ShopQuery | You load the whole file, about a million rows, into DuckDB. [`../shop/make_events.py`](../shop/README.md) makes your web events from it |
| P3 ShopQuery warehouse | You build a star in SQL Server from it, and `make_changes.py` gives you a customer change batch |
| P4 SalesBoard, P11 | `make_monthly.py` cuts twelve raw monthly files from it; the same files are on the kit's release for the Power BI service |
| P13 SalesBoard at scale | [`../salesboard-scale/make_scale.py`](../salesboard-scale/README.md) grows it to 10 million lines |

This folder holds the scripts. The data itself is never in the kit or in your repository: it lives in `~/pbi-data/`.

| File | What it does |
|---|---|
| `get_retail.py` | Downloads the published workbook and saves it as one CSV file, `~/pbi-data/retail/online_retail_II.csv`. |
| `make_changes.py` | Writes your own customer change batch, `~/pbi-data/shopquery/customer_changes.csv`, for the slowly changing dimension in P3. |
| `make_monthly.py` | Writes twelve raw monthly files, `~/pbi-data/salesboard/monthly/2010-04.csv` … `2011-03.csv`, for P4's Power Query folder. |

## Source and licence

- **Dataset:** "Online Retail II", UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/502/online+retail+ii
- **DOI:** https://doi.org/10.24432/C5CG6D
- **Creator:** Daqing Chen. Donated to the repository on 20 September 2019.
- **What it is:** every sale of a UK-based online shop from 1 December 2009 to 9 December 2011. The shop sells gift-ware for all occasions, and many of its customers are wholesalers (shops that buy to sell again).
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/legalcode
  You may copy, change and share the data, also for paid work such as this course, if you credit the source, link the licence and say what you changed.
- **What the kit changes:** `get_retail.py` converts the workbook from Excel (`.xlsx`) to CSV, joins its two worksheets into one file, and adds two columns, `Sheet` and `SheetRow`. It does not change any value. `make_monthly.py` cuts monthly files and rewrites the dates (see below); `make_changes.py` makes up a change batch.

**Citation** (as the UCI page gives it). Copy it into the README of every project that uses this data:

```text
Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D.
```

**Licence line** to copy with it:

```text
Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Converted from .xlsx to one CSV file with the course kit's get_retail.py: the two worksheets joined, and the columns Sheet and SheetRow added.
```

The UCI page is not connected with this course and does not endorse it.

## Get the data

Run it once, in Git Bash. The file lives outside your repository, in `~/pbi-data/retail/`, and every later script reads it from there:

```bash
uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail
```

`--out ~/pbi-data/retail` is also the default, so you may leave it out. The first lines of the script (between `# /// script` and `# ///`) tell uv that it needs Python 3.12 and the package `openpyxl`, which reads Excel files. uv builds a separate environment for the script, so your own project is not changed.

It downloads `https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip` (45,622,418 bytes) and converts the workbook inside it. On the build laptop this took about 2 minutes on 26 November 2026. You see:

```text
Downloading https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip (about 45 MB) ...
  10 MB
  20 MB
  30 MB
  40 MB
Converting the workbook to CSV (about 2 minutes) ...
Sheet Year 2009-2010: 525,461 rows
Sheet Year 2010-2011: 541,910 rows
Wrote C:/Users/<you>/pbi-data/retail/online_retail_II.csv: 1,067,371 rows, 10 columns
```

The result, `online_retail_II.csv`, is 116,441,405 bytes (about 111 MB). Git must not commit it: keep it in `~/pbi-data/retail/`.

- **Slow internet?** Download the zip once, for example from a centre computer, then run `uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail --zip <path to online+retail+ii.zip>`.
- **Stopped half-way?** Run the same command again. The script writes `online_retail_II.csv.part` first and renames it only at the end, so a half-written file never looks finished.
- **`WARNING: expected 1,067,371 rows`?** The publisher may have changed the file. Tell your mentor before you go on: the briefs' numbers come from this exact file.

## The ten columns

The file is UTF-8, comma separated, with one header line. A value with a comma in it is in double quotes, so read it with `csv`, DuckDB or pandas, never with `split(",")`.

| # | Column | What it holds | Example |
|---|---|---|---|
| 1 | `Invoice` | The invoice number: 6 digits. It starts with `C` for a cancellation and with `A` for a bad-debt adjustment. | `489434`, `C489449` |
| 2 | `StockCode` | The product code: usually 5 digits and an optional letter. Some codes are services, not products, such as `POST`. | `85048`, `79323P` |
| 3 | `Description` | The product name. Empty when missing. | `PINK CHERRY LIGHTS` |
| 4 | `Quantity` | Units on this invoice line, a whole number. Negative on cancellations and stock adjustments. | `12`, `-1` |
| 5 | `InvoiceDate` | Date and time of the invoice, `YYYY-MM-DD HH:MM:SS`. The seconds are always `00`. | `2009-12-01 07:45:00` |
| 6 | `Price` | Unit price in pounds sterling (£), with up to 3 decimals. The course does not convert it to rupees. | `6.95`, `18`, `0.001` |
| 7 | `Customer ID` | The customer number: a 5-digit whole number. Empty when the customer is unknown. | `13085` |
| 8 | `Country` | The country where the customer lives. | `United Kingdom` |
| 9 | `Sheet` | The worksheet the row came from: `Year 2009-2010` or `Year 2010-2011`. Added by the kit. | `Year 2009-2010` |
| 10 | `SheetRow` | The row number in that worksheet. Row 2 is the first data row, because row 1 is the header. Added by the kit. | `2` |

The UCI page still lists older column names (`InvoiceNo`, `UnitPrice`, `CustomerID`). The file uses the names above.

## Known problems

Every number below was measured on the published file on 13 November 2026, and the totals checked again on 24 and 26 November 2026. Your profile in the map and in ShopQuery (P2) should find the same numbers.

1. **The two sheets overlap.** 1 to 9 December 2010 is in both sheets, row for row: 1,088 invoices and 22,523 rows in each. The file has 1,067,371 rows; without the first sheet's copy it has 1,044,848. The course keeps the second sheet's copy.
2. **Cancellations.** 19,494 rows on 8,292 invoices start with `C`. One of them (invoice `C496350`, stock code `M`, "Manual") has a positive quantity.
3. **Missing customer.** 243,007 rows (22.8%) have no `Customer ID`. 98.8% of them are in the United Kingdom. Once the overlap is left out, 235,287 rows have no customer.
4. **Stock adjustments.** 3,457 rows have a negative quantity but are not cancellations. All of them have price 0 and no customer. Their descriptions are notes such as "damages", "thrown away" or "?".
5. **Bad-debt adjustments.** 6 rows have an invoice starting with `A` and the stock code `B`. 5 of them have a negative price.
6. **Missing description.** 4,382 rows have no description. 4 descriptions are only digits (`20713`, `21494`, `22467`, `22719`).
7. **Codes that are not products.** For example `POST` (postage), `DOT` (dotcom postage), `M` (manual), `C2` (carriage), `D` (discount), `S` (samples), `BANK CHARGES`, `AMAZONFEE`, `ADJUST`, `CRUK` (CRUK commission), `TEST001`, and 9 gift-voucher codes that start with `gift_0001_`.
8. **One product, two spellings.** 173 stock codes appear in both upper and lower case, such as `85123A` and `85123a`. 1,232 codes have more than one description. One code has a space at the end (`47503J `).
9. **Repeated lines.** 42,638 pairs of `Invoice` and `StockCode` appear on more than one row in the whole file (21,234 once the overlap is left out). 34,335 rows are exact copies of another row (11,812 once the overlap is left out). The course keeps them as separate invoice lines.
10. **Customers with two countries.** 13 customers appear with two countries, for example customer 12370 with Austria and Cyprus.
11. **Country names that are not countries, or not standard.** `EIRE` (Ireland), `RSA` (South Africa), `USA`, `Unspecified`, `European Community`, `Channel Islands` and `West Indies`.
12. **Money is in pounds sterling**, not rupees.

**Control totals without the overlap** (the first sheet's rows from 1 December 2010 left out): **1,044,848 rows**, `SUM(Quantity)` 10,441,844, and `SUM(Quantity * Price)` **18,909,762.118**. Your loads in the map, P2 and P3 must reach the same three numbers.

## Your customer change batch: `make_changes.py` (P3)

After `get_retail.py`, from any folder in Git Bash, run:

```bash
uv run ~/pbi-kit/data/retail/make_changes.py --student <your-id>
```

`<your-id>` is your GitHub username in lower case. The script reads `~/pbi-data/retail/online_retail_II.csv` (`--raw <path>` reads another copy) and writes `~/pbi-data/shopquery/customer_changes.csv` (`--out <path>` writes elsewhere). It uses only the Python standard library; on the build laptop it took about 25 seconds. You see:

```text
Wrote C:/Users/<you>/pbi-data/shopquery/customer_changes.csv: 60 rows (40 moves, 10 new customers, 10 with no change)
```

If the retail file is missing, it stops and prints the `get_retail.py` command to run first.

The file is UTF-8 with LF line endings, has the header `customer_id,country,changed_on` and 60 rows in random order, one row per customer:

| Kind | Rows | What it is |
|---|---|---|
| Move | 40 | An existing customer who now lives in another country, from the date `changed_on`. |
| New customer | 10 | A customer id from 19001 to 19999. The file's largest id is 18287, so these customers have no sales yet. |
| No change | 10 | An existing customer with the country they already have. Your SCD code must add nothing for these rows. |

How the rows are chosen:

- Rows of the first sheet dated from 2010-12-01 are left out, as in your fact table.
- Moves and no-change rows use only customers with exactly one country in the file, never one of the 13 customers with two countries.
- A moved customer has sales on at least two different days, and `changed_on` is one of those days other than the first. So each moved customer has sales before the change and sales on or after it, and both versions of the customer get fact rows.
- The new country of a move is one of France, Germany, Netherlands, Spain, Belgium, Switzerland, Portugal, Australia, Sweden, Italy, Norway and Denmark, and never the old country.
- A no-change row and a new customer get a `changed_on` in 2011, before 2011-12-10. Dates are ISO dates, such as `2011-05-29`.

The same `--student` always gives the same batch, on any computer and any Python version from 3.12. Capital letters and spaces around the id do not matter. Your mentor can make your batch again to check your numbers. Different students get different batches, so the countries that change in your "then and now" query differ from a classmate's. Running the script twice writes the same file again.

`make_changes.py` checks its own batch before it writes the file. If a rule above is broken, it stops with a message and writes nothing. The batch is made up for practice; it is not part of the published data.

## Twelve monthly files: `make_monthly.py` (P4)

The shop's export system writes one raw CSV file per month. `make_monthly.py` cuts those files for the twelve months of the shop's fiscal year 2011, **April 2010 to March 2011**, from your copy of Online Retail II. It needs no option:

```bash
uv run ~/pbi-kit/data/retail/make_monthly.py
```

It reads `~/pbi-data/retail/online_retail_II.csv` (`--source <path>` reads another copy) and writes `2010-04.csv` … `2011-03.csv` into `~/pbi-data/salesboard/monthly/` (`--out <folder>` writes elsewhere). If the retail file is missing, it stops and prints the `get_retail.py` command to run first. On the build laptop it took about 90 seconds, and the files take 42 MB. It uses only the Python standard library. Running it twice writes the same files again.

```text
Reading C:/Users/<you>/pbi-data/retail/online_retail_II.csv ...
Wrote C:/Users/<you>/pbi-data/salesboard/monthly/2010-04.csv: 34,057 lines
...
Wrote C:/Users/<you>/pbi-data/salesboard/monthly/2011-03.csv: 36,748 lines
Done: 12 files, 497,339 lines. Check them with: uv run ~/pbi-kit/data/retail/make_monthly.py --check
```

`--check` reads the files already in the folder, compares each one's lines and total with the table below, and ends with `Check: OK`.

What is in each file:

- **Every line of the month** whose `InvoiceDate` falls in it: sales, cancellations (invoices starting with `C`) and adjustments, in the order of the published file. The overlap week of December 2010 is in it once.
- UTF-8 without a byte-order mark, commas between values, one header line, LF line endings. A value with a comma in it is in double quotes (7,644 descriptions have a comma).
- The columns `Invoice`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `Price`, `Customer ID`, `Country`, with the values of the published file, except:
  - `InvoiceDate` is written the way the export system writes it, **day first, without seconds**: `dd/mm/yyyy HH:MM`, for example `01/04/2010 07:49` for 1 April 2010.
  - `Customer ID` is a whole number, and empty when the customer is unknown.
- **From January 2011 the export has a `Channel` column.** The files `2011-01.csv`, `2011-02.csv` and `2011-03.csv` have nine columns.

| File | Lines | Cancellation lines | No customer | Invoices | `SUM(Quantity * Price)` | Bytes |
|---|---:|---:|---:|---:|---:|---:|
| `2010-04.csv` | 34,057 | 626 | 6,224 | 1,892 | 590,580.43 | 2,874,765 |
| `2010-05.csv` | 35,323 | 983 | 5,719 | 2,418 | 615,322.83 | 2,970,201 |
| `2010-06.csv` | 39,983 | 793 | 8,033 | 2,216 | 679,786.61 | 3,367,864 |
| `2010-07.csv` | 33,383 | 734 | 5,637 | 2,017 | 575,236.36 | 2,817,029 |
| `2010-08.csv` | 33,306 | 573 | 6,364 | 1,877 | 656,776.34 | 2,814,442 |
| `2010-09.csv` | 42,091 | 812 | 6,705 | 2,375 | 853,650.43 | 3,568,473 |
| `2010-10.csv` | 59,098 | 1,041 | 8,537 | 2,965 | 1,045,168.35 | 5,021,022 |
| `2010-11.csv` | 78,015 | 1,194 | 16,525 | 3,669 | 1,422,654.64 | 6,603,468 |
| `2010-12.csv` | 42,481 | 728 | 15,631 | 2,025 | 748,957.02 | 3,561,737 |
| `2011-01.csv` | 35,147 | 701 | 13,235 | 1,476 | 560,000.26 | 3,181,362 |
| `2011-02.csv` | 27,707 | 475 | 7,344 | 1,393 | 498,062.65 | 2,520,403 |
| `2011-03.csv` | 36,748 | 699 | 8,926 | 1,983 | 683,267.08 | 3,342,893 |
| **All twelve** | **497,339** | 9,359 | 108,880 | 26,306 | **8,929,463.01** | 42,643,659 |

April to June 2010 together: 109,363 lines and 1,885,689.87. Measured on 26 November 2026 with DuckDB 2.0.1, reading the files with `read_csv('*.csv', union_by_name = true, timestampformat = '%d/%m/%Y %H:%M')`.

The files are a changed copy of Online Retail II: cut by month, the dates rewritten and one column added by the kit. Credit them with the citation and licence line above.

## The same files on the kit's release: `salesboard-monthly` (P11)

In P11 the Power BI service reads the monthly files from the internet instead of your laptop. The kit's GitHub release `salesboard-monthly` holds the same twelve files, byte for byte as `make_monthly.py` writes them, and one more file, `files.csv`, the list of the files. The service reads `files.csv` on every refresh to know which files exist.

`files.csv` has the header `file,month_start,lines` and twelve rows, `month_start` as `yyyy-mm-dd`:

```text
file,month_start,lines
2010-04.csv,2010-04-01,34057
2010-05.csv,2010-05-01,35323
...
2011-03.csv,2011-03-01,36748
```

The value for the Power Query parameter **`ReleasePath`** (the part of each address after `https://github.com/`, with the slash at the end):

```text
Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/
```

Your query joins it to `https://github.com` with `Web.Contents("https://github.com", [RelativePath = ReleasePath & <file name>])`, so the service sees one fixed address.

Each file's full address:

| File | Address |
|---|---|
| `files.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/files.csv |
| `2010-04.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2010-04.csv |
| `2010-05.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2010-05.csv |
| `2010-06.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2010-06.csv |
| `2010-07.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2010-07.csv |
| `2010-08.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2010-08.csv |
| `2010-09.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2010-09.csv |
| `2010-10.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2010-10.csv |
| `2010-11.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2010-11.csv |
| `2010-12.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2010-12.csv |
| `2011-01.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2011-01.csv |
| `2011-02.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2011-02.csv |
| `2011-03.csv` | https://github.com/Anaxionai/pbi-v3-kit/releases/download/salesboard-monthly/2011-03.csv |

Opening an address in a browser downloads the file: you see the header line `Invoice,StockCode,Description,Quantity,InvoiceDate,Price,Customer ID,Country` (with `Channel` from `2011-01.csv`). The release files are Online Retail II cut by the kit, under the same CC BY 4.0 licence: credit them with the citation and licence line above, adding "Cut into monthly files by the course kit's make_monthly.py".

`files.csv` is only on the release. `make_monthly.py` does not write it into your own `monthly/` folder, so a Power Query folder that appends every file there reads only the twelve months.
