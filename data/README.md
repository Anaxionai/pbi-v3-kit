# The course's data: a guide to every dataset

Every dataset the course uses is either a small file in this folder or something a kit script downloads or makes on your laptop. This page lists them all: where each comes from, its licence and the credit line you copy, how big it is, which script makes it and where the file lands, and whether a sample is in the kit. Each folder's own README has the details; this page is the map.

**Data never goes into Git.** Every script writes into a folder per product under `~/pbi-data/` (in Windows `C:\Users\<you>\pbi-data`), outside your repository. A script's `--out` option writes somewhere else. Commit queries, code, measures and text evidence, and at most a 200-row sample when a brief asks for one.

**Your own data.** The generators take `--student <your-id>`, your GitHub username in lower case. The same id always gives the same data on any computer, so your mentor can make yours again; no two students get the same numbers.

## At a glance

| Dataset | Folder | Kind | Licence | OK in a paid course? | Script → default output | Size on your laptop | In the kit |
|---|---|---|---|---|---|---|---|
| Online Retail II (UCI) | [`retail/`](retail/README.md) | real sales of a UK online shop, Dec 2009 to Dec 2011 | CC BY 4.0 | yes, with credit | `get_retail.py` → `~/pbi-data/retail/online_retail_II.csv` | 116 MB, 1,067,371 rows | script only |
| Customer change batch | [`retail/`](retail/README.md) | made up from Online Retail II's customers, per student | CC BY 4.0 (source) + MIT | yes | `make_changes.py --student <your-id>` → `~/pbi-data/shopquery/customer_changes.csv` | 60 rows, about 1.6 KB | script only |
| Twelve monthly files | [`retail/`](retail/README.md) | Online Retail II cut by month, April 2010 to March 2011 | CC BY 4.0 | yes, with credit | `make_monthly.py` → `~/pbi-data/salesboard/monthly/` | 42.6 MB, 497,339 lines | script; the same files on the release `salesboard-monthly` |
| Launchpad sheets | [`sheets/`](sheets/README.md) | Online Retail II samples, some rows changed on purpose | CC BY 4.0 | yes, with credit | none (files in the kit) | under 250 KB each | `month-sales`, `published-total`, `finance-march` |
| SalesDesk exports | [`salesdesk/`](salesdesk/README.md) | Online Retail II months made messy, per student | CC BY 4.0 | yes, with credit | `make_exports.py --student <your-id>` → `~/pbi-data/salesdesk/` | 8.6 MB, 3 months | `products.csv`, `countries.csv`, `sample/` (2 months) |
| SalesBoard targets | [`salesboard/`](salesboard/README.md) | made up near Online Retail II's sales, per student | CC BY 4.0 (source) + MIT | yes | `make_targets.py --student <your-id>` → `~/pbi-data/salesboard/targets.xlsx`, `targets.csv` | 33 KB, 984 targets | script; `managers.csv` |
| UK bank holidays | [`holidays/`](holidays/README.md) | public facts, 2009 to 2012 | Open Government Licence v3.0 | yes, with credit | none (read from the kit) | 5.3 KB, 114 rows | `holidays.csv` |
| IPL season (Cricsheet) | [`ipl/`](ipl/README.md) | real cricket, ball by ball, 2026 season | ODC-By 1.0 | yes, with credit | none (files in the kit) | 2.6 MB, 17,523 rows | `season.csv`, `results.csv`, `home-venues.csv` |
| IPL match files (Cricsheet) | [`ipl/`](ipl/README.md) | every IPL match since 2008, JSON | ODC-By 1.0 | yes, with credit | `get_matches.py` → `~/pbi-data/matchstats/matches/` | 106 MB, 1,243 files | script only |
| Shop web events (G1) | [`shop/`](shop/README.md) | synthetic events for Online Retail II's real customers, per student | MIT (+ credit Online Retail II) | yes | `make_events.py --student <your-id>` → `~/pbi-data/shopquery/web_events.csv` | 121 MB, about 1.4 million rows | script only |
| SplitTest (G2) | [`splittest/`](splittest/README.md) | synthetic shop orders and an A/B test, per student | MIT | yes | `make_experiment.py --student <your-id>` → `~/pbi-data/splittest/` | 7.5 to 13 MB, 5 files | script only |
| ProfitView (G3) | [`profitview/`](profitview/README.md) | synthetic ledger and budget of a made-up retailer, per student | MIT | yes | `make_ledger.py --student <your-id>` (`--monthly` in P12) → `~/pbi-data/profitview/` | 24 MB (48 MB with `--monthly`) | script only |
| ChurnWatch (G4) | [`churnwatch/`](churnwatch/README.md) | synthetic subscription business with fake personal data, per student | MIT | yes | `make_subscribers.py --student <your-id>` → `~/pbi-data/churnwatch/` | 18 to 29 MB, 6 files | script only |
| SalesBoard at scale (G5) | [`salesboard-scale/`](salesboard-scale/README.md) | synthetic star shaped like Online Retail II, per student | MIT (+ credit Online Retail II) | yes | `make_scale.py --student <your-id>` → `~/pbi-data/salesboard-scale/` | about 800 MB (10 million lines) or 151 MB (`--profile 8gb`, 2 million) | script only |
| Staff turnover (capstone brief) | [`../capstone/briefs/`](../capstone/briefs/staff-turnover.md) | invented staff of a made-up delivery company, per student | MIT | yes | `make_staff.py --student <your-id>` → `~/pbi-data/capstone/` | about 0.5 MB, 7 files | script only |

Sizes were measured on the course build laptop on 25 and 26 November 2026; a generator's sizes differ a little from id to id.

## Online Retail II and everything cut from it

**Source:** Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D (page: https://archive.ics.uci.edu/dataset/502/online+retail+ii). Every sale of a UK-based online gift-ware shop from 1 December 2009 to 9 December 2011.

**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. It allows copying, changing and sharing, **also commercially, so also in a paid course**, as long as you credit the source, link the licence and say what you changed. The data holds anonymous customer numbers and countries, no names.

**Credit line** (add the "changed" part that fits the file you used):

```text
Sales data: Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Converted to CSV and changed by the Anaxion AI course kit.
```

| What | Script and command | Default output | Used in | What the kit changed |
|---|---|---|---|---|
| The whole file | `uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail` (2 minutes) | `~/pbi-data/retail/online_retail_II.csv` | the map, P2, P3; read by the scripts below | joined the two worksheets, added `Sheet` and `SheetRow` |
| Customer change batch | `uv run ~/pbi-kit/data/retail/make_changes.py --student <your-id>` | `~/pbi-data/shopquery/customer_changes.csv` | P3 | made-up moves, new customers and no-change rows |
| Monthly files | `uv run ~/pbi-kit/data/retail/make_monthly.py` (`--check` to check) | `~/pbi-data/salesboard/monthly/2010-04.csv` … `2011-03.csv` | P4, P11 (from the kit's release `salesboard-monthly`) | cut by month, dates written day first, a `Channel` column from January 2011 |
| Launchpad sheets | none: `month-sales.xlsx`/`.csv`, `published-total.xlsx`/`.csv`, `finance-march.csv` in [`sheets/`](sheets/README.md) | download from GitHub | Launchpad weeks 1 and 2 | a sample of March and April 2011, categories added, a few rows changed on purpose |
| SalesDesk exports | `uv run ~/pbi-kit/data/salesdesk/make_exports.py --student <your-id>` | `~/pbi-data/salesdesk/` | P1 | March to May 2011 made messy; lookup tables added |
| SalesBoard targets | `uv run ~/pbi-kit/data/salesboard/make_targets.py --student <your-id>` (`--check` to check) | `~/pbi-data/salesboard/targets.xlsx`, `targets.csv` | P4 | targets made up near the sales to named customers |

**Samples in the kit:** [`sheets/`](sheets/README.md) (2,005 and 528 invoice lines, 350 invoices), [`salesdesk/sample/`](salesdesk/README.md) (March and April 2011 for the id `sample`, with their control totals), and the lookup tables [`salesdesk/products.csv`](salesdesk/products.csv) and [`salesdesk/countries.csv`](salesdesk/countries.csv).

**The release `salesboard-monthly`** holds the twelve monthly files and their list `files.csv` for the Power BI service in P11. Its addresses and the `ReleasePath` value are in [`retail/README.md`](retail/README.md). The files are Online Retail II cut by the kit, under the same licence and credit line.

## Cricsheet: the IPL

**Source:** Cricsheet, https://cricsheet.org/: ball-by-ball data of cricket matches. The kit's `season.csv` holds the 2026 IPL season (74 matches); `results.csv` and `home-venues.csv` hold its results and each team's home grounds; `get_matches.py` downloads every IPL match since 2008 as JSON (`ipl_json.zip`, about 5 MB).

**Licence:** Open Data Commons Attribution License 1.0 (ODC-By 1.0), https://opendatacommons.org/licenses/by/1-0/. It allows use, sharing and changes, **also in a paid course**, with a notice that credits Cricsheet; a shared copy of the data keeps the same licence. [`ipl/NOTICE.md`](ipl/NOTICE.md) has the details. The data names professional cricketers as published on public scorecards.

**Credit line:**

```text
Match data from Cricsheet (https://cricsheet.org/), licensed under the Open Data Commons Attribution License 1.0 (https://opendatacommons.org/licenses/by/1-0/).
```

| What | Script and command | Default output | Used in |
|---|---|---|---|
| One season, one row per ball | none: [`ipl/season.csv`](ipl/season.csv) (17,523 rows, 2,630,140 bytes) | download from GitHub, or `~/pbi-kit/data/ipl/season.csv` | Launchpad, the map, P7 |
| Results and home grounds | none: [`ipl/results.csv`](ipl/results.csv) (148 rows), [`ipl/home-venues.csv`](ipl/home-venues.csv) (13 rows) | download from GitHub | Launchpad task 12 |
| Every match as JSON | `uv run ~/pbi-kit/data/ipl/get_matches.py --out ~/pbi-data/matchstats/matches` (16 seconds) | `~/pbi-data/matchstats/matches/` (1,243 files on 26 November 2026) | P7 |

## UK bank holidays

**Source:** the UK government's bank-holiday pages for 2009 to 2012 (Directgov, nidirect and GOV.UK, read in the Internet Archive's copies), written into [`holidays/holidays.csv`](holidays/README.md) by the kit: 114 rows, three regions. P4 reads it from the kit's raw address, given in its README.

**Licence:** Open Government Licence v3.0, https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/. It allows copying, changing and sharing, **also commercially, so also in a paid course**, with the attribution line.

**Credit line:**

```text
Contains public sector information licensed under the Open Government Licence v3.0 (https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). UK bank holidays 2009-2012 from GOV.UK, Directgov and nidirect, collected by the course kit.
```

## The kit's generators (synthetic data, MIT)

These five scripts make data up from your id. The scripts, the data they make and their READMEs are under the kit's MIT licence ([`../LICENSE`](../LICENSE)), so **they can be used in a paid course**; no row belongs to a real company or person. Two of them borrow the shape of Online Retail II, so credit that dataset too when you publish from them.

| Generator | Command | Default output | Files | Used in | Credit |
|---|---|---|---|---|---|
| G1 shop web events, [`shop/`](shop/README.md) | `uv run ~/pbi-kit/data/shop/make_events.py --student <your-id>` (about a minute; it reads `~/pbi-data/retail/online_retail_II.csv`) | `~/pbi-data/shopquery/web_events.csv` | 1 file, about 1.4 million rows, 121 MB | P2 | MIT kit output; the customers and order days are Online Retail II's: credit it as above |
| G2 SplitTest, [`splittest/`](splittest/README.md) | `uv run ~/pbi-kit/data/splittest/make_experiment.py --student <your-id>` | `~/pbi-data/splittest/` | `users.csv`, `assignments.csv`, `orders.csv`, `events.csv`, `shop_orders.csv`; 7.5 to 13 MB | P8 | "Synthetic data made by the course kit's make_experiment.py (MIT)." |
| G3 ProfitView, [`profitview/`](profitview/README.md) | `uv run ~/pbi-kit/data/profitview/make_ledger.py --student <your-id>`; add `--monthly` in P12 | `~/pbi-data/profitview/` | `chart_of_accounts.csv`, `cost_centres.csv`, `gl_lines.csv`, `budget.csv`; with `--monthly` also `ledger/` (24 files) and `next-month/2026-04.csv`, `next-month/budget-2026-04.csv`; 24 MB (48 MB) | P9, P12 | "Synthetic data made by the course kit's make_ledger.py (MIT)." |
| G4 ChurnWatch, [`churnwatch/`](churnwatch/README.md) | `uv run ~/pbi-kit/data/churnwatch/make_subscribers.py --student <your-id>` | `~/pbi-data/churnwatch/` | `customers.csv`, `plans.csv`, `subscriptions.csv`, `usage_monthly.csv`, `tickets.csv`, `payments.csv`; 18 to 29 MB | the map (week 4), P10 | "Synthetic data made by the course kit's make_subscribers.py (MIT). The names, emails and phone numbers are made up." |
| G5 SalesBoard at scale, [`salesboard-scale/`](salesboard-scale/README.md) | `uv run ~/pbi-kit/data/salesboard-scale/make_scale.py --student <your-id>` (or `--profile 8gb`; it reads `~/pbi-data/retail/online_retail_II.csv`) | `~/pbi-data/salesboard-scale/` | Parquet: `fact_sales/part-NNN.parquet`, `dim_date.parquet`, `dim_product.parquet`, `dim_customer.parquet`; about 800 MB, or 151 MB with `--profile 8gb` | P13 | MIT kit output shaped like Online Retail II: credit it as above |

Each generator README says how to run it, every file and column, its `--check` option and how long it takes. Check commands and the exact way to run each script are there; the commands above are the short form.

ChurnWatch's names, emails and phone numbers look like personal data on purpose: treat them as if they were real (mask them, never publish them), as its README says.

## Other kit files with data

- [`salesboard/managers.csv`](salesboard/README.md): 4 rows mapping made-up test managers to countries, for P11's row-level security. MIT; no real person.
- [`salesdesk/products.csv`](salesdesk/products.csv) and [`salesdesk/countries.csv`](salesdesk/countries.csv): lookup tables the kit built from Online Retail II (categories and regions are the kit's own); CC BY 4.0 for the codes and names, credit as above.

## Data the course points to but the kit does not hold

- **Adventure Works DW 2020** (Microsoft's sample Power BI model, MIT licence) for the P6 cards: linked from [`../try-it.md`](../try-it.md).
- **Capstone datasets**: each capstone brief in `capstone/briefs/` names its own public dataset, with the publisher's licence quoted (a capstone dataset must allow use in a paid course) and its credit line, or a kit generator.
- **Public data you find yourself** (Launchpad task 32 and the capstone): before you use it, find its licence on the publisher's page. CC BY, ODC-By and the Open Government Licence allow a paid course with credit; a "non-commercial" (NC) licence, "all rights reserved" or no licence at all does not.
