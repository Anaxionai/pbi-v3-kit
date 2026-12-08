# ProfitView: a company's general ledger and budget (P9, P12)

ProfitView is a finance team's month-end pack. This folder holds the script that makes **your own** finance data: the chart of accounts, the cost centres, two years of general ledger lines and the monthly budget.

The company is made up. It is a mid-sized retailer that sells through its online store, through marketplaces and in three shops, and keeps its books in rupees. Its financial year runs from April to March (the same as SalesBoard's), and the data covers two full financial years: **FY2024-25 and FY2025-26, 1 April 2024 to 31 March 2026**. Sales grow over the two years and peak every October and November, so a forecast has something to find.

| File | What it is |
|---|---|
| `make_ledger.py` | Makes your data. Python standard library only: nothing to install, no download |
| `test_make_ledger.py` | The course team's tests for the script. You never need to run them |

## Make your data

In Git Bash:

```bash
uv run ~/pbi-kit/data/profitview/make_ledger.py --student <your-id>
```

`<your-id>` is your GitHub username in lower case. The same id always gives exactly the same files, on any computer, so your mentor can make your data again to check your numbers. Another student's id gives a different company with different numbers, so compare methods with classmates, not totals.

For ProfitView part 2 (P12, the Fabric lakehouse) add `--monthly`. It writes the same four files plus the ledger split into monthly files:

```bash
uv run ~/pbi-kit/data/profitview/make_ledger.py --student <your-id> --monthly
```

### What you see when it works

With `--student sample --monthly` (your row counts differ by a few hundred, your sizes by a little):

```text
Making ProfitView data for student sample in C:/Users/<you>/pbi-data/profitview ...
Wrote C:/Users/<you>/pbi-data/profitview/chart_of_accounts.csv: 88 rows, 3.6 KB
Wrote C:/Users/<you>/pbi-data/profitview/cost_centres.csv: 11 rows, 0.4 KB
Wrote C:/Users/<you>/pbi-data/profitview/gl_lines.csv: 282,770 rows, 23.4 MB
Wrote C:/Users/<you>/pbi-data/profitview/budget.csv: 1,968 rows, 57.4 KB
Wrote C:/Users/<you>/pbi-data/profitview/ledger/: 24 monthly files (2024-04 to 2026-03), 282,770 rows, 23.4 MB
Wrote C:/Users/<you>/pbi-data/profitview/next-month/2026-04.csv: 11,515 rows, 955.5 KB
Wrote C:/Users/<you>/pbi-data/profitview/next-month/budget-2026-04.csv: 79 rows, 2.3 KB
Check: OK
Done in 13.0 seconds.
```

Without `--monthly` the `ledger/` and `next-month/` lines are missing. The last two lines matter: `Check: OK` means the script read every file back and it is exactly what your id should give.

### Options

| Option | What it does |
|---|---|
| `--student <id>` | Required. Your GitHub username in lower case (capital letters and spaces around it are ignored). It chooses your company |
| `--out <folder>` | Where to write. Default `~/pbi-data/profitview/`. The folder is created if it is missing |
| `--monthly` | Also write `ledger/2024-04.csv` to `ledger/2026-03.csv`, `next-month/2026-04.csv` and `next-month/budget-2026-04.csv` (P12) |
| `--check` | Write nothing. Re-read the files in `--out`, check their columns, keys, row counts and totals against what your id should give, and print `OK` or the first problem. It also checks `ledger/` and `next-month/` when they exist |
| `--scale <n>` | For the course team's quick tests: fewer, bigger sales lines (0.01 to 1). Leave it out: your project uses the default, 1 |
| `--help` | Explain every option |

Running the script again is safe: it replaces its own files in `--out` and touches nothing else. If you ran it without `--monthly` after a run with it, the old `ledger/` and `next-month/` files stay where they were (they are the same files, because your id gives the same data).

**Never commit these files.** They live in `~/pbi-data/profitview/`, outside your repository; Power Query reads them through the `DataFolder` parameter.

## The files

Every file is UTF-8 CSV with one header row, commas between values, LF line endings, no quotes, dates as `YYYY-MM-DD`, `.` as the decimal point and no thousands separators. Amounts are rupees with two decimals.

Two type rules save you hours:

- **Read every id column as text**, not as a number: `account_id` holds `PL` in one row, and codes such as `4110` must match between files. In Power Query set their type to Text.
- **Read `amount` as a fixed decimal**, not a floating-point number, so totals come out exact to the paisa. In Power Query use Fixed decimal number; in DuckDB `DECIMAL(18,2)`. With a floating-point type, a sum of 280,000 amounts ends in digits such as `.6400007`, and two totals that should match differ in the eighth decimal.

In DuckDB both go in `read_csv`: `types = {'account_id': 'VARCHAR', 'amount': 'DECIMAL(18,2)'}`.

### `chart_of_accounts.csv`: the account hierarchy

88 rows: a parent-child tree with four levels. Level 1 is the whole P&L, level 2 a section, level 3 an account group, level 4 an account. **Ledger lines are posted to level-4 accounts only; the budget is set for level-3 account groups.**

| Column | Type | What it holds |
|---|---|---|
| `account_id` | text | The node's code: `PL`, a section (`4000`), a group (`4100`) or an account (`4110`) |
| `account_name` | text | Its name, such as `Online sales` |
| `parent_id` | text | The `account_id` of the node above it. Empty for `PL`, the top of the tree |
| `account_type` | text | `Revenue`, `COGS`, `Opex` or `Other` (the section it belongs to). Empty for `PL` |
| `sign` | whole number | `-1` or `1`: how the P&L shows the node (below) |
| `level` | whole number | 1 to 4 |
| `sort_order` | whole number | The row's place in the P&L, top to bottom (1 to 88). Sort the matrix by it |

The sections and account groups (each group holds two to eight accounts, 67 accounts in all):

| Section (level 2) | `account_type` | `sign` | Account groups (level 3) |
|---|---|---|---|
| `4000` Revenue | Revenue | -1 | `4100` Product sales, `4200` Returns and discounts, `4300` Other revenue |
| `5000` Cost of sales | COGS | 1 | `5100` Cost of goods sold, `5200` Freight and delivery, `5300` Payment and marketplace fees, `5400` Supplier rebates |
| `6000` Operating expenses | Opex | 1 | `6100` Staff costs, `6200` Premises, `6300` Marketing, `6400` Technology, `6500` Administration, `6600` Depreciation |
| `7000` Other income and expense | Other | -1 | `7100` Finance income, `7200` Finance costs, `7300` Other gains and losses |

`PL` Profit and loss has `sign` -1.

**How the signs work.** The ledger stores amounts the way accountants post them: a debit (a cost) is positive, a credit (income) is negative. To show a node the way a P&L does, multiply the sum of its `amount` by its own `sign`:

- Revenue: `-1 x SUM(amount)` is a positive number, sales minus returns and discounts. Costs: `1 x SUM(amount)` is a positive number.
- Inside a section every node has the section's sign, so accounts add up to their group and groups add up to their section, including lines that reduce their section (returns inside Revenue show as negative revenue, rebates inside Cost of sales as negative costs).
- The sections do **not** add up to the P&L: net profit is Revenue minus Cost of sales minus Operating expenses plus Other income and expense, which is the same as `-1 x SUM(amount)` over every line. Gross profit is Revenue minus Cost of sales.

The first five rows:

```csv
account_id,account_name,parent_id,account_type,sign,level,sort_order
PL,Profit and loss,,,-1,1,1
4000,Revenue,PL,Revenue,-1,2,2
4100,Product sales,4000,Revenue,-1,3,3
4110,Online sales,4100,Revenue,-1,4,4
4120,Shop sales,4100,Revenue,-1,4,5
```

### `cost_centres.csv`: where money is earned or spent

11 rows, the same for every student:

| Column | Type | What it holds |
|---|---|---|
| `cost_centre_id` | text | `CC110` to `CC340` |
| `cost_centre_name` | text | Its name |
| `cost_centre_group` | text | `Sales channel`, `Operations` or `Central` |

```csv
cost_centre_id,cost_centre_name,cost_centre_group
CC110,Online store,Sales channel
CC120,City centre shop,Sales channel
CC130,Mall shop,Sales channel
CC140,Station shop,Sales channel
CC150,Marketplaces,Sales channel
```

The other six: `CC210` Warehouse and delivery and `CC220` Customer service (Operations); `CC310` Marketing, `CC320` Finance and administration, `CC330` Technology and `CC340` People (Central).

### `gl_lines.csv`: the general ledger

About 282,000 rows (282,770 for `--student sample`), one per ledger line, over 730 days. Shops bank their takings every hour, online orders settle every hour, marketplaces pay out twice a day, and invoices, salaries, rent and month-end entries arrive as they would in a real company.

| Column | Type | What it holds |
|---|---|---|
| `line_id` | whole number | The line's number, 1 upwards, in the order the lines were keyed in. Unique |
| `journal_id` | text | The journal the line belongs to, such as `J0000001`, numbered in the order journals were keyed in. A journal holds one or more lines posted together |
| `posting_date` | date | The date the line counts on in the accounts. **The P&L uses this date** |
| `entered_date` | date | The day the finance team keyed the line in: the posting date or up to three days later |
| `account_id` | text | A level-4 account in `chart_of_accounts.csv` |
| `cost_centre_id` | text | A cost centre in `cost_centres.csv` |
| `amount` | decimal | Rupees: debit positive, credit negative (above). Sales are negative, costs positive |
| `description` | text | What the line is, in plain words, such as `Takings 14:00 Mall shop` or `Rent 2025-04 Warehouse` |

Two facts about this ledger:

- It is an **extract of the profit-and-loss accounts only**. The other side of each journal (cash, bank, stock, suppliers) sits on the balance sheet, which ProfitView does not use, so a journal's lines do not add up to zero.
- The finance team **closes each month on the 5th of the next month**: the month-end pack for June is final on 5 July.

The first five rows for `--student sample`:

```csv
line_id,journal_id,posting_date,entered_date,account_id,cost_centre_id,amount,description
1,J0000001,2024-04-01,2024-04-01,4120,CC120,-10322.53,Takings 10:00 City centre shop
2,J0000001,2024-04-01,2024-04-01,5120,CC120,5406.58,Cost of goods 10:00 City centre shop
3,J0000001,2024-04-01,2024-04-01,5310,CC120,130.06,Card fees 10:00 City centre shop
4,J0000001,2024-04-01,2024-04-01,5320,CC120,9.29,Wallet fees 10:00 City centre shop
5,J0000001,2024-04-01,2024-04-01,4330,CC120,-255.48,Warranty sales 10:00 City centre shop
```

### `budget.csv`: the monthly budget

About 2,000 rows (1,968 for `--student sample`): one per month, account group and cost centre that has a budget. The finance team set it before each financial year, rounded to whole thousands of rupees (whole hundreds for small lines).

| Column | Type | What it holds |
|---|---|---|
| `month` | text | `YYYY-MM`, from `2024-04` to `2026-03` |
| `account_group_id` | text | A **level-3 account group** in `chart_of_accounts.csv`, such as `4100`. Never an account: the budget is not set at account level |
| `cost_centre_id` | text | A cost centre in `cost_centres.csv` |
| `amount` | decimal | Rupees, with the **same signs as the ledger**: budgeted sales are negative, budgeted costs positive |

So the ledger (daily, by account) and the budget (monthly, by account group) are two facts at two grains; they meet on month, account group and cost centre.

```csv
month,account_group_id,cost_centre_id,amount
2024-04,4100,CC110,-28494000.00
2024-04,4100,CC120,-9263000.00
2024-04,4100,CC130,-8763000.00
2024-04,4100,CC140,-8187000.00
2024-04,4100,CC150,-12698000.00
```

### With `--monthly`: `ledger/` and `next-month/` (P12)

- `ledger/2024-04.csv` to `ledger/2026-03.csv`: 24 files, the same columns as `gl_lines.csv`. Each file holds the lines **keyed in that month** (by `entered_date`), the way a finance system exports a month's work. Together they hold exactly the rows of `gl_lines.csv`, in the same order. These are the bronze files you land in the lakehouse (`Files/ledger/`).
- `next-month/2026-04.csv`: April 2026, the month after the last one, about 11,500 rows with the same columns. Its `line_id` and `journal_id` carry on from where `gl_lines.csv` stops. It is **not** in `gl_lines.csv`: in P12 you drop it into the lakehouse to prove that next month's file flows through to the P&L.
- `next-month/budget-2026-04.csv`: the budget for April 2026, the first month of the next financial year (FY2026-27). It has the **same columns as `budget.csv`** (`month,account_group_id,cost_centre_id,amount`), `month` is `2026-04` on every row, and it has one row per account group and cost centre that has a budget (79 rows for `--student sample`), with the same signs and rounding as `budget.csv`. It is **not** in `budget.csv`: in P12 you drop it into the lakehouse's `Files/budget` folder together with the April ledger file, so April's actual can be compared with its budget.

The first five rows of `next-month/2026-04.csv` for `--student sample`:

```csv
line_id,journal_id,posting_date,entered_date,account_id,cost_centre_id,amount,description
282771,J0057603,2026-04-01,2026-04-01,4120,CC120,-11239.64,Takings 10:00 City centre shop
282772,J0057603,2026-04-01,2026-04-01,5120,CC120,5927.41,Cost of goods 10:00 City centre shop
282773,J0057603,2026-04-01,2026-04-01,5310,CC120,141.62,Card fees 10:00 City centre shop
282774,J0057603,2026-04-01,2026-04-01,5320,CC120,10.12,Wallet fees 10:00 City centre shop
282775,J0057603,2026-04-01,2026-04-01,4230,CC120,375.59,Discounts 10:00 City centre shop
```

## Sizes and run times

Measured on 25 November 2026 on the course build laptop (Windows 11, Python 3.15 through uv); an 8 GB student laptop takes up to about twice as long.

| Run | Files | Size on disk | Time |
|---|---|---|---|
| default | 4 files, about 282,000 ledger rows | 23.4 MB | 9 to 10 seconds |
| `--monthly` | 4 files + 24 monthly files + 2 next-month files | 47.7 MB | 13 to 15 seconds (20 seconds on 26 November 2026) |
| `--check` | reads the files, writes nothing | | about 11 seconds |

The script holds the whole ledger in memory while it works: about 280 MB at its peak with `--monthly`, which an 8 GB laptop has to spare.

`gl_lines.csv` fits in Excel (its limit is 1,048,576 rows) but opens slowly; use Power Query or DuckDB for it.

## A first look with DuckDB

```bash
cd ~/pbi-data/profitview
duckdb -markdown -c "SELECT COUNT(*) AS lines, MIN(posting_date) AS first_day, MAX(posting_date) AS last_day, -SUM(amount) AS net_profit FROM read_csv('gl_lines.csv', types = {'account_id': 'VARCHAR', 'amount': 'DECIMAL(18,2)'})"
```

You see one row: your line count (about 282,000), `2024-04-01`, `2026-03-31` and your company's net profit for the two years in rupees, a positive number with two decimals (`-SUM(amount)`, because income is posted negative). Your mentor holds the true numbers for your id.

## Source and licence

The data is **synthetic**: made by `make_ledger.py` from your id, with no real company, person or transaction in it. Names of shops, cost centres and products are generic. The script and the data it makes are released under the MIT licence with the rest of the kit; you may use, share and publish the data, for example in your portfolio.
