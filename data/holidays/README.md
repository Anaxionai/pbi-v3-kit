# UK bank holidays, 2009 to 2012

The shop's sales run from December 2009 to December 2011, and SalesBoard's date table reaches into 2012. On a bank holiday the shop sells little or nothing, so the course marks those days in the date table: P3 fills `dw.dim_date.is_holiday` from this file, and P4 reads it straight from the web into Power Query.

| File | What it is | Size |
|---|---|---|
| `holidays.csv` | Every bank holiday in England and Wales, Scotland and Northern Ireland, 2009 to 2012: 114 rows | 5,336 bytes |

gov.uk's own bank-holiday file (https://www.gov.uk/bank-holidays.json) starts in 2018, so the kit wrote the older years out once from the government's pages of the time (see Source).

## The columns

UTF-8, comma separated, one header line, LF line endings. A name with a comma in it would be in double quotes (none has one today). Rows are sorted by `region` (in the order below), then by `date`.

| Column | What it holds | Example |
|---|---|---|
| `date` | The day, as an ISO date `yyyy-mm-dd` | `2011-04-29` |
| `name` | The holiday's name as the government page gives it. A day off given because the holiday fell on a weekend ends in `(substitute day)` | `Boxing Day (substitute day)` |
| `region` | Which part of the UK has the holiday, with gov.uk's own keys: `england-and-wales`, `scotland` or `northern-ireland` | `england-and-wales` |

A date can appear in more than one region, so **filter `region` before you join the file to a date table**. The shop is in England, so the course uses `england-and-wales`.

| Region | 2009 | 2010 | 2011 | 2012 | All |
|---|---:|---:|---:|---:|---:|
| `england-and-wales` | 8 | 8 | 9 | 9 | 34 |
| `scotland` | 9 | 9 | 10 | 10 | 38 |
| `northern-ireland` | 10 | 10 | 11 | 11 | 42 |

England and Wales, 2009 to 2011 (25 dates): 2009-01-01, 04-10, 04-13, 05-04, 05-25, 08-31, 12-25, 12-28; 2010-01-01, 04-02, 04-05, 05-03, 05-31, 08-30, 12-27, 12-28; 2011-01-03, 04-22, 04-25, 04-29 (the royal wedding), 05-02, 05-30, 08-29, 12-26, 12-27. In 2012: 01-02, 04-06, 04-09, 05-07, 06-04, 06-05 (the Queen's Diamond Jubilee), 08-27, 12-25, 12-26. The SalesBoard-at-scale generator (P13) uses the same 2009 to 2011 dates.

Check the file with DuckDB:

```bash
duckdb -markdown -c "SELECT year(date) AS year, COUNT(*) AS holidays FROM read_csv('~/pbi-kit/data/holidays/holidays.csv') WHERE region = 'england-and-wales' GROUP BY ALL ORDER BY year"
```

It prints 8, 8, 9 and 9 for 2009 to 2012.

## The raw address (P4)

Power BI reads the file from the web. In **Get data > Web**, paste the file's raw address:

```text
https://raw.githubusercontent.com/Anaxionai/pbi-v3-kit/main/data/holidays/holidays.csv
```

Opening it in a browser shows the file as text; the first line is `date,name,region`. On your laptop the same file is `~/pbi-kit/data/holidays/holidays.csv` (after `git -C ~/pbi-kit pull`).

## Source and licence

- **Source:** the UK government's bank-holiday pages, read in the Internet Archive's copies on 26 November 2026:
  - 2009 to 2011, England and Wales and Scotland: Directgov, "Bank holidays and British Summer Time" (`direct.gov.uk/en/Governmentcitizensandrights/LivingintheUK/DG_073741`, copies of 27 March 2009 and 6 January 2011);
  - 2009 and 2010, Northern Ireland: the same Directgov page (27 March 2009); 2011, Northern Ireland: nidirect, "Bank holidays" (`nidirect.gov.uk/bank-holidays`, copy of 2 May 2011);
  - 2012, all three regions: GOV.UK, `https://www.gov.uk/bank-holidays.json` (copy of 30 October 2012).
  The days themselves are set by the Banking and Financial Dealings Act 1971 and royal proclamations (for example the royal wedding on 29 April 2011 and the Diamond Jubilee on 5 June 2012).
- **Licence:** Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
  It allows copying, changing and sharing, also commercially (so also in a paid course), if you give the attribution line below.
- **What the kit changed:** it copied the dates into one CSV file, used gov.uk's region keys, wrote "(substitute day)" into the names that the pages mark with a star, and used plain apostrophes.

**Attribution line** to copy into your README:

```text
Contains public sector information licensed under the Open Government Licence v3.0 (https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). UK bank holidays 2009-2012 from GOV.UK, Directgov and nidirect, collected by the course kit.
```
