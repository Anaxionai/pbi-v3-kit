# SalesBoard: sales targets and the managers table (P4, P11)

SalesBoard compares the shop's sales with **monthly targets per country**. The shop's data has no targets, so the kit makes them for you, near the real sales. In P11 the managers table decides which countries each manager may see.

| File | What it is | Used in |
|---|---|---|
| `make_targets.py` | Makes your own `targets.xlsx` (a wide sheet, one row per country, one column per month) and `targets.csv` (the same targets in long form) | P4 |
| `managers.csv` | Which countries each test manager may see, for row-level security: 4 rows, 223 bytes | P11 |

## Make your targets: `make_targets.py`

After `get_retail.py` (see [`../retail/README.md`](../retail/README.md)), run in Git Bash:

```bash
uv run ~/pbi-kit/data/salesboard/make_targets.py --student <your-id>
```

`<your-id>` is your GitHub username in lower case. The script reads `~/pbi-data/retail/online_retail_II.csv` (`--source <path>` reads another copy) and writes two files into `~/pbi-data/salesboard/` (`--out <folder>` writes elsewhere). It needs the package `openpyxl`, which the first lines of the script ask uv for. On the build laptop it took under a minute. You see:

```text
Wrote C:/Users/<you>/pbi-data/salesboard/targets.xlsx: 41 countries x 24 months
Wrote C:/Users/<you>/pbi-data/salesboard/targets.csv: 984 rows
Grand total: <your grand total> (the bottom-right cell of the sheet)
```

If the retail file is missing, it stops and prints the `get_retail.py` command to run first. The same id always gives the same targets, on any computer, so your mentor can make yours again; classmates get different targets. Running it twice is safe: it writes the same targets again.

Check the two files at any time, without writing anything:

```bash
uv run ~/pbi-kit/data/salesboard/make_targets.py --student <your-id> --check
```

It reads both files back, checks every total and that the two files hold the same targets, and ends with `Check: OK`.

### `targets.xlsx`

One sheet, `Targets`, laid out the way a sales director would type it (about 10 KB):

| Cell or range | What it holds |
|---|---|
| A1 | `Country` |
| B1 to Y1 | 24 month headers, **written as text**: `2010-01`, `2010-02` … `2011-12` |
| Z1 | `Total` |
| A2 to A42 | 41 countries, A to Z, spelled as in Online Retail II (`EIRE`, `RSA`, `United Kingdom`) |
| B2 to Y42 | The target of each country and month, in **whole pounds** (£). A month in which the country had no sales to named customers has the target `0` |
| Z2 to Z42 | Each country's total over the 24 months |
| Row 43 | `Total`: each month's total, and the grand total in Z43 (bottom right) |

The totals are typed in as numbers, not formulas, so Excel and Power Query read the same values. Power Query must remove the `Total` row and the `Total` column before it unpivots, or every target is counted twice. After the unpivot you have **984 rows** (41 countries × 24 months), for every student.

The 41 countries are those with at least one sale to a named customer in 2010 or 2011. Hong Kong and Bermuda sold only to unknown customers in those years, so they have no row.

### `targets.csv`

The same targets in long form, for SQL Server (P4 loads it into `stage.targets`): UTF-8, LF line endings, the header `country,month_start,target` and 984 rows, no total rows. `month_start` is the first day of the month as `yyyy-mm-dd`; `target` is a whole number of pounds. About 23 KB.

```text
country,month_start,target
Australia,2010-01-01,0
Australia,2010-02-01,1101
```

### How the targets are made

**Targets are set for sales to named customers; sales with no customer ID have no target.** For each country and month the script adds up `Quantity * Price` over the lines with a `Customer ID` (cancellations included, the overlap week of December 2010 once), then sets the target a little above or below it: each country gets its own ambition, from 5% below to 12% above, and each month a little noise on top. Across a fiscal year the shop's real sales to named customers land within a few per cent of the targets, so a `Revenue vs Target` measure over named customers lands near 100%, with some months above and some below. A measure over all sales, unknown customers included, would look about 15 to 20% above target: that is why SalesBoard compares revenue of named customers only. December 2011 has sales for only nine days, so its targets are small.

The targets are made up by the kit from Online Retail II (CC BY 4.0). Credit the data with the citation in [`../retail/README.md`](../retail/README.md) and add: "Monthly targets made up by the course kit's make_targets.py."

## The managers table: `managers.csv` (P11)

Row-level security in P11 needs a table that says which countries each manager may see. `managers.csv` has the header `manager_upn,country` and one row per manager and country:

```text
manager_upn,country
uk-manager@<directory>.onmicrosoft.com,United Kingdom
europe-manager@<directory>.onmicrosoft.com,France
europe-manager@<directory>.onmicrosoft.com,Germany
europe-manager@<directory>.onmicrosoft.com,EIRE
```

- `uk-manager` and `europe-manager` are **made-up test users** that you create in your own Microsoft Entra directory in P11 task 10. Nobody signs in as them: you use them with the service's Test as role.
- `<directory>` is written literally. Replace it with your own directory's name (the part before `.onmicrosoft.com` in your Fabric user's address), for example with `sed -i 's/<directory>/<name>/' salesboard/managers.csv` after you copy the file.
- The country names are spelled exactly as in Online Retail II (`EIRE`, not Ireland; `United Kingdom`), so they match your `Country` table.

`managers.csv` is the kit's own (MIT licence) and holds no real person.
