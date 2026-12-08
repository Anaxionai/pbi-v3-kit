# Power BI Analyst: course kit

The course kit for the **Power BI analyst** track (PBI-V3, 28 weeks): Excel, SQL, Python and Power BI on real and generated business data.
It holds what your tasks need beyond your own work: the laptop setup guides, the course datasets and the scripts that make your own copies of them, the Guided starters, and the capstone briefs.
Your task briefs link to files in this kit.

## Get the kit

Run this once, in Git Bash in VS Code, in week 2 (Launchpad task 28, "Finish the laptop, part 1"):

```bash
git clone https://github.com/Anaxionai/pbi-v3-kit.git ~/pbi-kit
```

This makes the folder `~/pbi-kit`, which is `C:\Users\<your name>\pbi-kit` on Windows.
Keep it next to your course repository (`C:\pbi\<your repository>`), never inside it.

Check it: `ls ~/pbi-kit` lists `README.md`, `VERSIONS.md`, `setup`, `data`, `starters` and `capstone`.

Before week 2 you need no clone: week 1 briefs link to single files, which you open on GitHub and download with the **Download raw file** button.

## Update the kit

When a task says so, run:

```bash
git -C ~/pbi-kit pull
```

You see `Already up to date.` or a list of changed files.

Do not change the kit's files. Copy a file into your own folder first, then change your copy.
If `git pull` says your local changes would be overwritten, run `git -C ~/pbi-kit restore .`, then pull again.

Every command in the kit is written for **Git Bash** in VS Code on Windows 10 or 11. [`setup/windows.md`](setup/windows.md) sets it up.

## What is in the kit

| Path | What it is | Used in |
|---|---|---|
| [`README.md`](README.md) | This file | the whole course |
| [`LICENSE`](LICENSE) | The MIT licence for the kit's own code and text | — |
| [`.gitignore`](.gitignore) and [`.gitattributes`](.gitattributes) | Git settings you copy into your course repository in Launchpad task 28: what Git leaves out (data, `.venv/`, `.pbix`, Power BI's local settings and cache) and LF line endings for every text file | Launchpad, P4, all |
| [`VERSIONS.md`](VERSIONS.md) | The version of every tool and library the course uses, the date it was checked, and which Excel you need | the whole course |
| [`setup/windows.md`](setup/windows.md) | Laptop setup, week by week: Git, VS Code, Power BI Desktop and the Excel check (week 1); Git Bash in VS Code, `C:\pbi\`, uv, Python 3.12, DuckDB, `~/pbi-data`, Smart App Control (week 2); SQL Server 2025 Express, SSMS and sqlcmd (week 9); advice for 8 GB laptops | Launchpad, P3, P7 |
| [`setup/microsoft-account.md`](setup/microsoft-account.md) | Your own Azure free account, a Fabric user in its directory, Microsoft Authenticator and the 60-day Fabric trial (week 20), and the Desktop-only route if a step is refused | P11, P12, capstone 3 |
| [`setup/power-bi-project.md`](setup/power-bi-project.md) | Saving a report as a Power BI project, what to commit, the 260-character path limit, line endings, copying a project forward | P4 onwards |
| [`setup/coding-agent.md`](setup/coding-agent.md) | Using a coding agent safely in the capstone, and the `capstone/AGENT_LOG.md` entry | capstone 3 and 4 |
| [`try-it.md`](try-it.md) | Free sites where you practise each new idea in the browser | learn cards |
| [`data/README.md`](data/README.md) | The dataset guide: every dataset and generator, its source, licence and credit line, size, script and output folder | the whole course |
| [`data/sheets/`](data/sheets/README.md) | One clean month of shop sales, and a summary whose published total is wrong | Launchpad week 1 |
| [`data/ipl/`](data/ipl/README.md) | One IPL season as a flat CSV (`season.csv`), and `get_matches.py`, which downloads every ball of every match | Launchpad, P7 |
| [`data/retail/`](data/retail/README.md) | `get_retail.py` (two years of a shop's sales, UCI Online Retail II), `make_changes.py` (a customer change batch), `make_monthly.py` (twelve monthly CSV files) | the map, P2, P3, P4, P11 |
| [`data/salesdesk/`](data/salesdesk/README.md) | `make_exports.py` (your own messy monthly exports), the lookup tables and a sample | P1 |
| [`data/shop/`](data/shop/README.md) | `make_events.py`: your own web events for the funnel | P2 |
| [`data/salesboard/`](data/salesboard/README.md) | `make_targets.py`: your monthly sales targets and the managers table | P4, P11 |
| [`data/holidays/`](data/holidays/README.md) | UK bank holidays 2009 to 2012 | P4 |
| [`data/splittest/`](data/splittest/README.md) | `make_experiment.py`: your own checkout experiment | P8 |
| [`data/profitview/`](data/profitview/README.md) | `make_ledger.py`: your own chart of accounts, ledger and budget | P9, P12 |
| [`data/churnwatch/`](data/churnwatch/README.md) | `make_subscribers.py`: your own subscription business | P10 |
| [`data/salesboard-scale/`](data/salesboard-scale/README.md) | `make_scale.py`: SalesBoard at 10 million rows (or 2 million on an 8 GB laptop) | P13 |
| [`capstone/README.md`](capstone/README.md) | How the capstone works: the plan and its approval, your own tasks, weeks 24 to 28, the AI rules, the Friday demos, the final defence | capstone 1 to 4 |
| [`capstone/briefs/`](capstone/briefs/README.md) | Four business-case briefs, each with a vague request, a dataset you may use and what a strong answer shows | capstone 1 |
| [`capstone/plan-template/PLAN.md`](capstone/plan-template/PLAN.md) | The plan template whose headings the capstone 1 tasks fill | capstone 1 |
| [`starters/README.md`](starters/README.md) | What the starters are and how to use one | every project |
| `starters/p01-salesdesk/` | Guided starter | P1 |
| `starters/p02-shopquery/` | Guided starter | P2 |
| `starters/p03-shopquery-warehouse/` | Add-on: the warehouse T-SQL files as stubs | P3 |
| `starters/p04-salesboard/` | Guided starter: folders, query and measure stubs, `model.md` headings | P4 |
| `starters/p05-salesboard-dax/` | Add-on: measure stubs and test headers | P5 |
| `starters/p06-salesboard-report/` | Add-on: wireframe, report and usability headings, a theme skeleton | P6 |
| `starters/p07-matchstats/` | Guided starter: a Python project with `# %%` cells and skipped tests | P7 |
| `starters/p08-splittest/` | Guided starter: a Python project and `MEMO.md` headings | P8 |
| `starters/p09-profitview/` | Guided starter: folders, query and measure stubs, the forecast notes | P9 |
| `starters/p10-churnwatch/` | Guided starter: Power BI text-evidence stubs and a Python project | P10 |
| `starters/p11-salesboard-live/` | Add-on: security, refresh, app, dictionary and runbook headings | P11 |
| `starters/p12-profitview-fabric/` | Add-on: Fabric stubs and the Desktop-only `local-lake/` stub | P12 |
| `starters/p13-salesboard-scale/` | Add-on: the scale log headings and a Tabular Editor script stub | P13 |

## Where your data lives: `~/pbi-data/`

Data never goes into Git or into your course repository. Every kit script writes into a folder per product under `~/pbi-data/`, which is `C:\Users\<your name>\pbi-data` on Windows:

```text
~/pbi-data/
  retail/        profile/       salesdesk/      shopquery/      salesboard/
  matchstats/    splittest/     profitview/     churnwatch/     salesboard-scale/
```

`retail/` and `profile/` hold the map's data (weeks 3 and 4); the others are named after the product that uses them.

- Make the folder once, in week 2: `mkdir -p ~/pbi-data` ([`setup/windows.md`](setup/windows.md), Step 13). Each script makes its own product folder inside it.
- A script's `--out` option writes somewhere else, when a brief says so.
- Power BI and Excel find the data through one setting called `DataFolder`, for example `C:\Users\<your name>\pbi-data\salesboard`. The project tasks show you where to set it.
- If you delete a data folder, run the script again: it makes the same files again.

## Running the kit's Python scripts

Run them with `uv run`, from the folder your task names, for example:

```bash
uv run ~/pbi-kit/data/retail/get_retail.py --out ~/pbi-data/retail
```

A script that needs a library says so in its first lines (between `# /// script` and `# ///`), and `uv run` installs it in a separate place, so your own projects are not changed. A script that needs only Python runs as `uv run --no-project python ~/pbi-kit/<path>`. Every script prints its options with `--help`.

**Your own data.** The generators take `--student <your-id>`, where `<your-id>` is your GitHub username in lower case. The same id always gives the same data, and no two students get the same numbers.

## Line endings

The kit's `.gitattributes` makes Git store and check out every text file with LF line endings, on Windows too, and treats `.xlsx`, `.pbix`, `.parquet`, `.duckdb` and image files as binary. Power BI Desktop writes its project files with CRLF; [`setup/power-bi-project.md`](setup/power-bi-project.md) explains why that is safe.

## Licence and attribution

- **The kit's own work** (scripts, guides, starters, briefs) is under the MIT licence: see [`LICENSE`](LICENSE). Copyright 2026 Anaxion AI.
- **Each dataset keeps its own licence.** Its source, licence and credit line are in its README, and all of them are listed in [`data/README.md`](data/README.md). Credit the source whenever you publish a result, chart or report made from it. The two public datasets are:
  - **Online Retail II** (the shop's sales): Chen, D. (2012), UCI Machine Learning Repository, https://doi.org/10.24432/C5CG6D, under CC BY 4.0.
  - **Cricsheet** (IPL ball by ball): https://cricsheet.org/, under the Open Data Commons Attribution Licence 1.0.
- **Changed and invented data.** The kit cuts, reshapes and, for practice, deliberately damages copies of public data (the wrong total, the messy exports). Those changes are the kit's doing, not the publisher's. The generators (shop events, SplitTest, ProfitView, ChurnWatch, SalesBoard at scale) make up their data: every person, company and number in them is invented.
- **Tools keep their own licences.** Power BI Desktop, Excel and SQL Server Express are Microsoft products under Microsoft's terms; Power BI Desktop and SQL Server Express are free.
- No publisher named here is connected with the course or endorses it. Company and product names belong to their owners.
