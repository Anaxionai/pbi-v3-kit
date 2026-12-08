# Versions

The tools and libraries the course uses, the version of each, and where and when it was checked.
Briefs never name versions: when a version matters, a task points here.
**Checked on 25 November 2026** on each vendor's own page. The last section lists the pages.

How to read the tables:

- **Course version** means: install this version. A newer patch release (the last number) is fine.
- **Minimum** means: this version or any newer one.
- **Newest** means: the tool updates itself or Microsoft supports only its newest release, so you keep it up to date; the number is what was current on the date checked.

## On your laptop (Windows)

[`setup/windows.md`](setup/windows.md) installs these, week by week.

| Tool | Version | Kind | Checked | Notes |
|---|---|---|---|---|
| Windows | 10 or 11, 64-bit | minimum | 25 Nov 2026 | Power BI Desktop needs Windows 10 or later. SQL Server 2025 Express runs on Windows 10 and 11, Home and Pro |
| Memory | 8 GB | minimum | course decision | Microsoft's own minimum for Power BI Desktop is 2 GB free, 4 GB recommended. See "Laptops with 8 GB" in `setup/windows.md` |
| Screen | 1440 x 900, display scaling 100 % | minimum | 25 Nov 2026 | Microsoft's requirement for Power BI Desktop |
| Microsoft Excel | Excel 2021 or later; Microsoft 365 or Excel 2024 recommended | minimum | 25 Nov 2026 | See "Which Excel?" below |
| Power BI Desktop | newest, from the Microsoft Store: **2.160.1151.0** (November 2026 release, published 23 Nov 2026) | newest | 25 Nov 2026 | Free, 64-bit only. Microsoft supports only the newest version and releases one every month. The Store version updates itself and needs no administrator rights. Store product id `9NTXR16HNW1T` |
| Power BI report theme JSON schema | `reportThemeSchema-2.159.json` | course version | 30 Nov 2026 | The `$schema` line of a report theme (P6 task 9 copies it from `starters/p06-salesboard-report/theme/salesboard-theme.json`). 2.159 is the newest file in Microsoft's schema folder; there is no 2.160 file yet for Desktop 2.160. The theme skeleton was checked against 2.159 with a JSON Schema (Draft 7) validator. When a newer file appears, change the number in the `$schema` line |
| Git for Windows (Git Bash) | 2.56.1 (10 Nov 2026) | course version | 25 Nov 2026 | Any 2.45 or newer works. Course setting: `git config --global core.longpaths true` |
| VS Code | newest | newest | — | It updates itself. Extensions: **Python** and **Jupyter** (Microsoft) for `# %%` cells; **SQL Server (mssql)** (Microsoft) from week 9 |
| uv | 0.13.10 (24 Nov 2026) | course version | 25 Nov 2026 | Any 0.13 release. Tested with 0.13.7. `uv python pin --global 3.12` once |
| Python | 3.12.16 (25 Oct 2026) | course version | 25 Nov 2026 | Any 3.12 release, from `uv python install 3.12`. The newest Python is 3.15.2; the course stays on 3.12 (see "Smart App Control" in `setup/windows.md`) |
| DuckDB command-line tool | 2.0.1 (20 Nov 2026) | course version | 25 Nov 2026 | `uv tool install duckdb-cli` (PyPI package `duckdb-cli`, from the DuckDB Foundation). DuckDB 2.0 is a long-term support release. It installs `duckdb` and `duckdb-cli` |
| SQL Server 2025 Express | 2025 (17.x); latest update CU11, build 17.0.5065.9 (12 Nov 2026) | course version | 25 Nov 2026 | Free. Basic install, instance `SQLEXPRESS`, Windows authentication. Limits: 50 GB per database, 1,410 MB of memory for its data cache, 1 socket or 4 cores. From 2025, Express includes what was "Express with Advanced Services" |
| SQL Server Management Studio (SSMS) | 22.12.1 (17 Nov 2026) | newest | 25 Nov 2026 | Free. Installs through the Visual Studio Installer and updates there. Optional: the VS Code extension does the same job |
| VS Code MSSQL extension, "SQL Server (mssql)" | 1.48.0 (18 Nov 2026) | newest | 25 Nov 2026 | Free, from Microsoft. It updates itself |
| sqlcmd (Go) | 1.11.0 on GitHub (20 Nov 2026); `winget install sqlcmd` gave 1.10.0 on 25 Nov 2026 | minimum 1.10 | 25 Nov 2026 | MIT. winget id `Microsoft.Sqlcmd`. Tested: 1.11.0 connected to SQL Server 2025 Express (CU11) and printed pipe-separated results |

## Power BI helper tools (P13)

| Tool | Version | Kind | Checked | Notes |
|---|---|---|---|---|
| Tabular Editor 2 | 2.29.0 (11 Sep 2026) | course version | 25 Nov 2026 | Free and open source (MIT). The course uses version 2 only |
| DAX Studio | 3.6.2 (7 Nov 2026) | course version | 25 Nov 2026 | Free and open source (Microsoft Reciprocal License, Ms-RL). 3.7 pre-releases exist (the newest 7 Nov 2026): do not use them |
| Bravo for Power BI | 1.0.14 (5 Nov 2026) | course version | 25 Nov 2026 | Free and open source (MIT), from SQLBI |

## Which Excel?

The course needs **Excel 2021 or later** on Windows; **Microsoft 365 or Excel 2024** is recommended. Check yours in Excel: **File > Account > About Excel** (the first line names it).

| Feature | Microsoft 365 | Excel 2024 | Excel 2021 | Excel 2016 or 2019 | Route on older Excel |
|---|---|---|---|---|---|
| Power Query (Data > Get & Transform Data) | yes | yes | yes | yes | — |
| PivotTables, slicers, charts | yes | yes | yes | yes | — |
| `XLOOKUP` | yes | yes | yes | **no** | `INDEX` with `MATCH` |
| `XMATCH` | yes | yes | yes | **no** | `MATCH` |
| `FILTER` | yes | yes | yes | **no** | A helper column with `COUNTIF` (or the condition), then AutoFilter or a PivotTable |
| `UNIQUE` | yes | yes | yes | **no** | **Data > Remove Duplicates** on a copy, or a PivotTable |
| `SORT`, `SORTBY` | yes | yes | yes | **no** | **Data > Sort** on a copy |
| `SEQUENCE` | yes | yes | yes | **no** | Type 1 and 2, then drag the fill handle |
| `LET` | yes | yes | yes | **no** | Helper cells for each named part |
| `LAMBDA` | yes | yes | **no** | **no** | Write the formula out in full, or use a helper column |
| `TEXTSPLIT` | yes | yes | **no** | **no** | **Data > Text to Columns**, or `LEFT`, `MID` and `FIND` |

- Microsoft Support's pages list, under "Applies to": `XLOOKUP`, `XMATCH`, `FILTER`, `UNIQUE`, `SORT`, `SORTBY`, `SEQUENCE` and `LET` for Microsoft 365, the web, 2024 and 2021; `LAMBDA` and `TEXTSPLIT` for Microsoft 365, the web and 2024 only. The `XLOOKUP` page also says: "XLOOKUP is not available in Excel 2016 and Excel 2019."
- Power Query's page lists Microsoft 365, 2024, 2021, 2019 and 2016 on Windows, and says there is no Power Query on Excel 2016 and 2019 for Mac.
- Excel for the web (free with a Microsoft account) has all the functions above, if you want to try one your laptop lacks.
- Python in Excel is **not used**: it needs a paid Microsoft 365 licence.
- A brief that uses one of these functions has a line that starts `Older Excel (2016 or 2019):` with the route. If you have only Excel 2016 or 2019, tell your mentor in week 1.

## Python libraries

Add them to a project with `uv add`, for example `uv add "pandas==3.1.1"`. Your project's `uv.lock` pins the exact versions you get.
The kit's own scripts list what they need at their top, and `uv run` installs it for them.

| Package | Course version | Released | Notes |
|---|---|---|---|
| `duckdb` | 2.0.1 | 20 Nov 2026 | The same DuckDB as the command-line tool. Writes and reads Parquet without pyarrow. In DuckDB 2.0 some words are reserved: write `n_days`, not `days`, as a column alias. A relation (what `duckdb.sql(...)` or `con.sql(...)` returns) has no `.fetchone()` any more (`AttributeError: Relations no longer have fetchone()`): use `.fetchall()` (for one value, `.fetchall()[0][0]`) or `.df()`; `con.execute(...).fetchone()` still works (checked 30 Nov 2026) |
| `pandas` | 3.1.1 | 4 Nov 2026 | BSD-3-Clause |
| `numpy` | 2.5.5 | 15 Nov 2026 | Needs Python 3.12 or newer |
| `matplotlib` | 3.11.2 | 11 Sep 2026 | |
| `scipy` | 1.18.1 | 21 Aug 2026 | Statistics (P8) |
| `statsmodels` | 0.15.0 | 27 Aug 2026 | Statistics and regression. BSD-3-Clause |
| `scikit-learn` | 1.9.1 | 10 Sep 2026 | Only when a brief asks for it. BSD-3-Clause |
| `openpyxl` | 3.1.5 | 28 Jun 2024 | Reads and writes `.xlsx` files. MIT |
| `pytest` | 9.2.0 | 27 Oct 2026 | Run as `uv run pytest`, or `uv run python -m pytest` if Smart App Control blocks `pytest.exe` |
| `ruff` | 0.17.6 | 19 Nov 2026 | Lint and format: `uv run ruff check` |
| `ipykernel` | newest | — | VS Code asks to install it the first time you run a `# %%` cell. Say yes |
| `pyarrow` | 26.0.1 | 3 Nov 2026 | Only if a brief asks. pandas uses it for Parquet; Smart App Control blocks parts of it, so read and write Parquet with DuckDB instead |

## Tested on the build machine

On 25 November 2026, on Windows 11 in Git Bash, with uv 0.13.7 and Python 3.12.16:

- all the Python course versions above installed together and imported (`duckdb`, `pandas`, `numpy`, `matplotlib`, `scipy`, `statsmodels`, `scikit-learn`, `openpyxl`, `pytest`, `ruff`), and a small DuckDB-to-statsmodels regression ran;
- `uv tool install duckdb-cli` installed DuckDB 2.0.1, and `duckdb -markdown -c` printed a Markdown table;
- `sqlcmd` (Go) 1.11.0 connected to SQL Server 2025 Express CU11 (17.0.5065.9) in Microsoft's container image and printed `SELECT @@VERSION` and `-W -s "|"` output. Students install SQL Server natively on Windows with Windows authentication, which the build machine could not run;
- the kit's `.gitignore` and `.gitattributes` in a new repository with Git 2.56: a CRLF `.tmdl` file was stored with LF, a CRLF rewrite showed no change, and `cache.abf`, `localSettings.json`, `.pbix`, `.parquet`, `~$` lock files and nested `data/` folders were ignored.

Power BI Desktop, the Microsoft Store, Excel's function list on a real Excel 2021, the SQL Server installer, SSMS and the Power BI service could not run on the build machine. Mentors check them before each cohort.

## Where each version was checked (25 November 2026)

| What | Page |
|---|---|
| Power BI Desktop 2.160.1151.0 (published 23 Nov 2026) | https://www.microsoft.com/download/details.aspx?id=58494 |
| Power BI Desktop requirements and the Store install | https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop (updated 13 Oct 2026) |
| Power BI Desktop in the Microsoft Store | https://apps.microsoft.com/detail/9ntxr16hnw1t |
| Power BI's November 2026 update | https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new (updated 17 Nov 2026) |
| SQL Server 2025 editions and Express limits | https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025 (updated 18 Nov 2026) |
| SQL Server 2025 hardware and software requirements | https://learn.microsoft.com/en-us/sql/sql-server/install/hardware-and-software-requirements-for-installing-sql-server-2025 (updated 18 Nov 2026) |
| SQL Server 2025 builds (CU11, 17.0.5065.9) | https://support.microsoft.com/servicing/sql/sql-server-2025/kb5005684-build-versions |
| SQL Server 2025 Express download | https://www.microsoft.com/en-us/sql-server/sql-server-downloads |
| SSMS 22.12.1 and its installer | https://learn.microsoft.com/en-us/ssms/release-notes-22 (updated 18 Nov 2026), https://learn.microsoft.com/en-us/ssms/install/install |
| VS Code MSSQL extension 1.48.0 | https://marketplace.visualstudio.com/items?itemName=ms-mssql.mssql, https://github.com/microsoft/vscode-mssql/releases |
| sqlcmd (Go) 1.11.0 and `winget install sqlcmd` | https://github.com/microsoft/go-sqlcmd/releases, https://learn.microsoft.com/en-us/sql/tools/sqlcmd/sqlcmd-download-install (updated 19 Oct 2026) |
| Report theme JSON schema 2.159 (checked 30 Nov 2026) | https://github.com/microsoft/powerbi-desktop-samples/tree/main/Report%20Theme%20JSON%20Schema |
| Git for Windows 2.56.1 | https://git-scm.com/install/windows, https://github.com/git-for-windows/git/releases |
| uv 0.13.10 and its installer | https://github.com/astral-sh/uv/releases, https://docs.astral.sh/uv/getting-started/installation/ |
| Python 3.12.16 | https://www.python.org/downloads/ |
| DuckDB 2.0.1 (`duckdb`, `duckdb-cli`) | https://pypi.org/project/duckdb/, https://pypi.org/project/duckdb-cli/ |
| Python packages | https://pypi.org/project/pandas/, https://pypi.org/project/numpy/, https://pypi.org/project/matplotlib/, https://pypi.org/project/scipy/, https://pypi.org/project/statsmodels/, https://pypi.org/project/scikit-learn/, https://pypi.org/project/openpyxl/, https://pypi.org/project/pytest/, https://pypi.org/project/ruff/, https://pypi.org/project/ipykernel/, https://pypi.org/project/pyarrow/ |
| Tabular Editor 2.29.0 | https://github.com/TabularEditor/TabularEditor/releases |
| DAX Studio 3.6.2 and its licence | https://github.com/DaxStudio/DaxStudio/releases |
| Bravo 1.0.14 | https://github.com/sql-bi/Bravo/releases, https://bravo.bi/ |
| Excel functions by version | `XLOOKUP` https://support.microsoft.com/en-us/office/xlookup-function-b7fd680e-6d10-43e6-84f9-88eae8bf5929; `XMATCH` https://support.microsoft.com/en-us/office/xmatch-function-d966da31-7a6b-4a13-a1c6-5a33ed6a0312; `FILTER` https://support.microsoft.com/en-us/office/filter-function-f4f7cb66-82eb-4767-8f7c-4877ad80c759; `UNIQUE` https://support.microsoft.com/en-us/office/unique-function-c5ab87fd-30a3-4ce9-9d1a-40204fb85e1e; `SORT` https://support.microsoft.com/en-us/office/sort-function-22f63bd0-ccc8-492f-953d-c20e8e44b86c; `SORTBY` https://support.microsoft.com/en-us/office/sortby-function-cd2d7a62-1b93-435c-b561-d6a35134f28f; `SEQUENCE` https://support.microsoft.com/en-us/office/sequence-function-57467a98-57e0-4817-9f14-2eb78519ca90; `LET` https://support.microsoft.com/en-us/office/let-function-34842dd8-b92b-4d3f-b325-b8b8f9908999; `LAMBDA` https://support.microsoft.com/en-us/office/lambda-function-bd212d27-1cd1-4321-a34a-ccbf254b8b67; `TEXTSPLIT` https://support.microsoft.com/en-us/office/textsplit-function-b1ca414e-4c21-4ca0-b1b7-bdecace8a6e7 |
| Power Query in Excel versions | https://support.microsoft.com/en-us/office/about-power-query-in-excel-7104fbee-9e62-4cb9-a02e-5bfb1a6c536a |
| Python in Excel needs a paid licence | https://support.microsoft.com/en-us/office/python-in-excel-availability-781383e6-86b9-4156-84fb-93e786f7cab0 |
