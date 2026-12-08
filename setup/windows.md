# Set up your Windows laptop

This guide sets up a Windows laptop for the whole course, week by week: Excel, Git, VS Code and Power BI Desktop in week 1; Git Bash, uv, Python 3.12 and DuckDB in week 2; SQL Server Express in week 9.
**Git Bash inside VS Code is your terminal.** After each step, run its check and compare what you see with the step before you go on.
The course needs no Docker, no WSL and no Mac.

The version of every tool, and the date it was checked, is in [`VERSIONS.md`](../VERSIONS.md). Every download address below was opened on 25 November 2026.

## Before you start

- **Windows 10 or 11, 64-bit.** Press Windows+R, type `winver` and press Enter to see your version.
- **At least 8 GB of memory** (the course minimum) and **20 GB of free disk space** (Power BI Desktop, SQL Server Express, Python and the course data). Microsoft's own minimum for Power BI Desktop is 2 GB of free memory, with 4 GB or more recommended. Read "Laptops with 8 GB" at the end.
- **A screen of at least 1440 x 900.** Microsoft does not support lower resolutions, such as 1366 x 768, for Power BI Desktop: some buttons fall off the screen.
- **An administrator account** on the laptop, or a mentor who can type the administrator password for you. Git, VS Code, SQL Server and SSMS ask for it; Power BI Desktop from the Microsoft Store does not.
- **Excel 2021 or later.** Microsoft 365 or Excel 2024 is recommended. Step 1 checks it.

## When you do each step

| Week | Steps | Task |
|---|---|---|
| 1 | 1. Check your Excel version | Before Launchpad task 3 (your first spreadsheet) |
| 1 | 2. Git for Windows | Launchpad task 13 (the terminal card) |
| 1 | 3. VS Code | Launchpad task 14 ("Install Git, clone your repository and push your first commit"), which also clones your repository into `C:\pbi\` |
| 1 | 4. Power BI Desktop | Launchpad task 15 (the Power BI card), before task 16 |
| 2 | 5 to 8 and 12: Git Bash in VS Code, line endings, `C:\pbi\`, uv and Python 3.12, the kit | Launchpad task 28 ("Finish the laptop, part 1") |
| 2 | 9 to 11 and 13 to 15: UTF-8, the Python and Jupyter extensions, DuckDB, `~/pbi-data`, Smart App Control, display scaling | Launchpad task 29 ("Finish the laptop, part 2"), after task 28 |
| 9 | 16 to 18: SQL Server 2025 Express, SSMS or VS Code's MSSQL extension, `sqlcmd` | P3 task 7 ("Install SQL Server Express …") |

Run every command in **Git Bash**, unless a step says PowerShell.

# Week 1

## Step 1: Check your Excel version

1. Open Excel and start a blank workbook.
2. Select **File**, then **Account**, then **About Excel**.
3. Read the first line of the window that opens. It names your version, for example `Microsoft® Excel® for Microsoft 365 MSO (Version 2511 Build …) 64-bit` or `Microsoft® Excel® 2024 MSO …`.

What your version can do:

| Your version | What to do |
|---|---|
| **Microsoft 365** or **Excel 2024** | Nothing: you have every function the course uses |
| **Excel 2021** | Works, except `TEXTSPLIT` and `LAMBDA`. When a brief uses them, follow its line that starts "Older Excel" |
| **Excel 2016 or 2019** | Below the course minimum. Power Query works, but `XLOOKUP`, `FILTER`, `UNIQUE`, `SORT`, `LET` and the other new functions do not. Tell your mentor in week 1 |
| No desktop Excel | Tell your mentor in week 1. Excel for the web is free with a Microsoft account, but the course does not rely on it |

The full list of functions and versions is in [`VERSIONS.md`](../VERSIONS.md), under "Which Excel?".

**Check Power Query too:** select the **Data** tab. You see a group **Get & Transform Data** with **Get Data** in it.

## Step 2: Git for Windows (with Git Bash)

1. Open https://git-scm.com/install/windows and download **Git for Windows/x64 Setup.**
2. Run it and keep **every default option**. They include Git Bash and Git Credential Manager, which signs you in to GitHub in your browser.
3. Open **Git Bash** from the Start menu.

Check it in Git Bash:

```bash
git --version
```

You see `git version 2.` and more numbers, for example `git version 2.56.1.windows.1`.

## Step 3: VS Code

1. Open https://code.visualstudio.com/download and select **Windows** (the User Installer, x64).
2. Run it. Keep the defaults, and keep **Add to PATH** ticked.
3. Open VS Code from the Start menu.

Check it: close Git Bash, open it again, and run `code --version`. You see a version number such as `1.` and more.

## Step 4: Power BI Desktop, from the Microsoft Store

Power BI Desktop is free and runs only on Windows. Install it from the Microsoft Store: the Store version needs no administrator rights and updates itself every month. Microsoft supports only the newest version.

1. Open https://apps.microsoft.com/detail/9ntxr16hnw1t in your browser. It shows **Power BI Desktop** by Microsoft Corporation. (The short address https://aka.ms/pbidesktopstore opens the same page straight in the Microsoft Store app.)
2. Select **Install** (or **Get**, then **Open Store app**, then **Install**). The download is large: about 700 MB.
3. Start **Power BI Desktop** from the Start menu. A sign-in box may appear: close it. You do not need to sign in for any task until week 20.

Check it: in Power BI Desktop, select **Help**, then **About**. The **Version** line shows `2.` and more numbers, for example `2.160.1151.0`. Write the version down for Launchpad task 29.

- **Dialog boxes cut off, or a button you cannot reach?** Set display scaling to 100 % (Step 15).
- **Large black areas in the window?** Microsoft's own fix: press the Windows key, type `blurry`, select the option **Let Windows fix apps that are blurry** and turn it on, then restart Power BI Desktop.
- **No Microsoft Store on the laptop?** Download the installer from https://www.microsoft.com/download/details.aspx?id=58494 (select **Download**, file `PBIDesktopSetup_x64.exe`). It needs administrator rights and does not update itself: install each month's new version yourself. Never install both versions.
- **Mac?** Power BI Desktop does not run on macOS. Tell your mentor in week 1.

# Week 2: finish the laptop (Launchpad tasks 28 and 29)

Launchpad task 28 (part 1) is Steps 5 to 8 and Step 12; Launchpad task 29 (part 2) is Steps 9 to 11 and 13 to 15, done after task 28 because DuckDB is installed with uv and reads a file from the kit.

## Step 5: Make Git Bash the terminal in VS Code

1. In VS Code, press Ctrl+Shift+P and type `Terminal: Select Default Profile`. Press Enter.
2. Choose **Git Bash**.
3. Open a new terminal: in the top menu select **Terminal**, then **New Terminal**.

Check it: the prompt shows `MINGW64`, and `uname -s` prints a line that starts with `MINGW64`.
From now on, "run in Git Bash" means: in this terminal, inside VS Code.

## Step 6: Line endings in VS Code

Windows ends each line of a text file with two characters (CRLF), Linux and macOS with one (LF). The course stores every text file with LF, so your SQL, DAX, M and Python files look the same on every laptop and in every diff.

1. In VS Code, open **Settings** (Ctrl+,) and search for `eol`.
2. Set **Files: Eol** to `\n`.

Check it: open a new file (Ctrl+N). The status bar at the bottom right shows `LF`, not `CRLF`. In Git Bash, this prints the setting, `"files.eol": "\n"`:

```bash
grep eol "$APPDATA/Code/User/settings.json"
```

Power BI Desktop still writes its own files with CRLF. That is fine: the kit's `.gitattributes` handles it (see [`power-bi-project.md`](power-bi-project.md)).

## Step 7: The course repository at `C:\pbi\`, and long paths

Power BI saves a report as hundreds of small files in deep folders. Windows refuses to save a file whose full path is longer than 260 characters, and Power BI Desktop then fails to save. So the course repository lives in a short folder, `C:\pbi\` (in Git Bash: `/c/pbi/`). It is also outside OneDrive, which Power BI projects must avoid.

1. Launchpad task 14 cloned your repository into `C:\pbi\`. Check where it is:

   ```bash
   ls /c/pbi
   ```

   You see your repository's name.

2. If it is somewhere else (or `ls` says `No such file or directory`): push all your work from the old copy first (`git push`), then clone it again in the short folder and use **only** that copy from now on:

   ```bash
   mkdir -p /c/pbi && cd /c/pbi
   git clone <your repository address>
   ```

   The address is on your repository's GitHub page, under **Code**, **HTTPS**. Delete the old copy once you have checked that the new one has all your files.

3. Let Git handle long paths too:

   ```bash
   git config --global core.longpaths true
   ```

4. Open the repository in VS Code: `code /c/pbi/<your repository>`.

Check it:

```bash
cd /c/pbi/<your repository> && pwd -W && git status
git config --get core.longpaths
```

You see `C:/pbi/<your repository>`, then `On branch main` (or your branch), then `true`.

- `mkdir: cannot create directory '/c/pbi': Permission denied`: the laptop's owner has locked the C: drive. Ask your mentor; the fallback is `/c/Users/<your name>/pbi`, which is longer, so keep your folder names short.
- `core.longpaths` lets Git work with long paths. It does not help Power BI Desktop: the short folder does.

## Step 8: uv and Python 3.12

uv installs Python and runs your programs. Run this in **PowerShell** (Start menu, type `PowerShell`):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

It ends by saying where it installed uv: `C:\Users\<your name>\.local\bin`.
Close every terminal and VS Code, open VS Code again, open a Git Bash terminal, and run:

```bash
uv --version
uv python install 3.12
uv python pin --global 3.12
```

The last command makes Python 3.12 uv's default on your laptop. The course uses Python 3.12 even though newer versions exist.

Check it:

```bash
uv run --no-project python --version
```

You see `Python 3.12.` and more numbers, for example `Python 3.12.16`. This is the only Python you need: you never install Python from python.org. When a course command says `uv run`, uv starts Python for you.

In each new Python project, pin the version right after `uv init`:

```bash
uv init --bare --python 3.12
uv python pin 3.12
```

## Step 9: Python and UTF-8

In Git Bash, Python cannot print characters such as `£` or `₹` into a pipe or a file unless its UTF-8 mode is on. Turn it on once:

```bash
setx PYTHONUTF8 1
```

You see `SUCCESS: Specified value was saved.` Close and reopen VS Code. Check it:

```bash
uv run --no-project python -c "print('£1,250.50 ₹')" | cat
```

You see `£1,250.50 ₹`. An error that names `charmap` means the setting is not on yet: close every VS Code window and open it again.

## Step 10: VS Code's Python and Jupyter extensions

The course keeps Python analysis in `.py` files split into cells, never in `.ipynb` notebooks. A cell starts with a line `# %%`.

1. In VS Code, select **Extensions** (Ctrl+Shift+X).
2. Search for and install **Python** (publisher Microsoft) and **Jupyter** (publisher Microsoft).

Check it: make a file `check.py` with these two lines, and open it in VS Code.

```python
# %%
print(6 * 7)
```

You see **Run Cell** above `# %%`. Select it. VS Code may ask you to choose a Python: choose the one that says `3.12`. If it asks to install `ipykernel`, select **Install**. The result `42` opens in a pane on the right. Delete `check.py` afterwards.

## Step 11: The DuckDB command-line tool

DuckDB is a database that runs inside one program, with no server. You use its command-line tool from the Launchpad to P2 and beside Python later. Install it with uv:

```bash
uv tool install duckdb-cli
```

You see `+ duckdb-cli==2.0.1` (or a newer 2.0 version) and `Installed 2 executables: duckdb, duckdb-cli`.

Check it:

```bash
duckdb --version
duckdb -markdown -c "SELECT 6 * 7 AS answer"
```

The first line starts with `v2.0.1` (or a newer `v2.0.` version). The second prints a small table with `42`.

- A line `warning: ... is not on your PATH`, or later `duckdb: command not found`: run `uv tool update-shell`, then close and reopen VS Code.
- Python uses its own copy of DuckDB (`uv add duckdb` in a project). Both read the same files.
- Do not install DuckDB with `winget`: it may give you an older version.

## Step 12: Clone the course kit

The kit holds the course's data files, the scripts that make your own copies of the data, the Guided starters and the capstone briefs:

```bash
git clone https://github.com/Anaxionai/pbi-v3-kit.git ~/pbi-kit
```

Check it: `ls ~/pbi-kit` lists `README.md`, `VERSIONS.md`, `setup`, `data`, `starters` and `capstone`.
Update it when a task says so: `git -C ~/pbi-kit pull`.

Then copy the kit's Git settings into the top folder of your course repository:

```bash
cd /c/pbi/<your repository>
cp ~/pbi-kit/.gitignore ~/pbi-kit/.gitattributes .
git add --renormalize .
git status
```

`git add --renormalize .` stores every text file you already committed with LF line endings, as the new `.gitattributes` says. `git status` lists `.gitignore`, `.gitattributes` and perhaps some of your earlier files (their line endings changed, not their text). Commit them with the rest of your task (`git add -A`, `git commit`, `git push`).

Check it: `git check-ignore -v week1/data/x.csv` prints `.gitignore:7:data/` and `week1/data/x.csv`, which means Git leaves out any `data/` folder in your task folders. (The file need not exist.)

## Step 13: The data folder, `~/pbi-data`

Data never goes into your course repository. Every kit script writes into a folder per product in `~/pbi-data/`:

```bash
mkdir -p ~/pbi-data
ls -d ~/pbi-data && cygpath -w ~/pbi-data
```

You see `/c/Users/<your name>/pbi-data` and then `C:\Users\<your name>\pbi-data`. You type the second form into Excel and Power BI when a task asks for the `DataFolder`.

Check that DuckDB can read a kit file through `~`:

```bash
duckdb -c "SELECT COUNT(*) FROM '~/pbi-kit/data/ipl/season.csv';"
```

You see a small table with the row count that the kit's `data/ipl/README.md` gives.

## Step 14: Smart App Control

Smart App Control is a Windows 11 security feature that blocks programs and program parts (DLL files) that are not signed or that Microsoft does not know. A new Windows 11 laptop may have it **on**. Then it blocks things the course needs from P7 (week 14):

- the small `python.exe` that uv puts in every project's `.venv` folder, so `uv run`, `uv add` and `uv run pytest` stop in every project;
- parts of `pyarrow` (compute and Parquet), so pandas fails when pyarrow is installed;
- uv's newest Python (3.15): Step 8's `uv python pin --global 3.12` avoids it;
- sometimes `pytest.exe`: then run tests as `uv run python -m pytest`, which does the same.

**Check whether it is on.** Open **Windows Security**, select **App & browser control**, then **Smart App Control settings**. It says On, Evaluation or Off. Or run this in PowerShell:

```powershell
(Get-MpComputerStatus).SmartAppControlState
```

It prints `On`, `Eval` or `Off`. On Windows 10 the command prints nothing or an error: Windows 10 has no Smart App Control, so you are done.

**Test it** in Git Bash, even if it says Off (the first run downloads the libraries):

```bash
uv run --no-project --with pandas --with pyarrow --with duckdb python -c "import pandas, pyarrow.parquet, duckdb; print('OK', pandas.__version__)"
mkdir -p ~/sac-test && cd ~/sac-test && uv init --bare --python 3.12 && uv python pin 3.12 && uv run python -c "print('project OK')"
cd ~ && rm -r ~/sac-test
```

Success prints `OK 3.1.1` (or a newer pandas), then a few lines from uv, then `project OK`.

If you see `An Application Control policy has blocked this file` or `Failed to spawn: python`, Smart App Control blocks the course's Python:

1. Open **Windows Security**, then **App & browser control**, then **Smart App Control settings**.
2. Select **Off**. Windows asks you to confirm: confirm.
3. Run the test again. It prints `OK` and `project OK`.

Do this only on a laptop that is yours. On a laptop that belongs to your centre or employer, ask its owner or your mentor first. Microsoft's page "What is Smart App Control?" says: "Recent Windows updates allow Smart App Control to be re‑enabled without requiring a clean installation." Keep Windows updated (Settings, Windows Update) before you switch it off, and keep Microsoft Defender Antivirus on either way.

## Step 15: Display scaling at 100 % for Power BI

Microsoft's requirement: if Windows makes text and apps bigger than 100 %, some Power BI Desktop dialog boxes do not show, and you cannot continue.

1. Open **Settings**, then **System**, then **Display**.
2. Under **Scale & layout** (Windows 11: **Scale**), choose **100%**.
3. Check that **Display resolution** is at least 1440 x 900.

Check it: in Power BI Desktop, select **File**, then **Options and settings**, then **Options**. The whole window fits on the screen, with **OK** and **Cancel** at the bottom. If text is too small at 100 % on your screen, switch to 100 % only while you use Power BI Desktop.

# Week 9: SQL Server (P3 task 7)

## Step 16: SQL Server 2025 Express

SQL Server Express is Microsoft's free database server. It runs as a Windows service in the background. The course database is at most a few hundred MB, far below Express's limit of 50 GB per database.

1. Open https://www.microsoft.com/en-us/sql-server/sql-server-downloads. Under **SQL Server 2025 Express**, select **Download now**. You get `SQL2025-SSEI-Expr.exe`.
2. Run it and select **Yes** when Windows asks for administrator rights.
3. Choose the installation type **Basic**.
4. Accept the licence terms, keep the install location, and select **Install**. It downloads and installs for 5 to 20 minutes.
5. The last screen says the installation completed and shows **INSTANCE NAME: SQLEXPRESS** and a **CONNECTION STRING** with `localhost\SQLEXPRESS`. Select **Close**. (Do not select **Install SSMS** here: Step 17 does it.)

Check it: press Windows+R, type `services.msc`, press Enter. The list has **SQL Server (SQLEXPRESS)** with the status **Running**.

- **The download stops or fails part-way** (a known problem on slow connections): run `SQL2025-SSEI-Expr.exe` again and choose **Download Media** instead of Basic. Download the Express package it offers, then run the `SETUP.exe` it gives you and choose **New SQL Server standalone installation**. Keep the instance name `SQLEXPRESS` and **Windows authentication mode**.
- **An older SQL Server is already installed?** Install this one beside it; keep the instance name `SQLEXPRESS` only if it is free, and tell your mentor the name you used.
- The course uses **Windows authentication** only: you never create a password for SQL Server.

## Step 17: SSMS, or the MSSQL extension in VS Code

You write and run T-SQL in one of two tools. SSMS is the full Windows tool; the VS Code extension keeps everything in one window. Either is fine; most analyst jobs use SSMS.

**SSMS 22**

1. Download the installer from https://aka.ms/ssms/22/release/vs_SSMS.exe and run `vs_SSMS.exe`. Select **Yes** for administrator rights, then **Continue**.
2. The Visual Studio Installer opens. You need no extra workloads: select **Install**. It takes 10 to 30 minutes.
3. Start **SQL Server Management Studio 22** from the Start menu. In **Connect to Server**:
   - **Server name**: `localhost\SQLEXPRESS`
   - **Authentication**: **Windows Authentication**
   - tick **Trust server certificate**
   - select **Connect**.

Check it: **Object Explorer** on the left shows `localhost\SQLEXPRESS (SQL Server 17.0…)`. Select **New Query**, type `SELECT @@VERSION;` and press F5. The result starts with `Microsoft SQL Server 2025`.

**Or: the MSSQL extension in VS Code**

1. In VS Code, open **Extensions** (Ctrl+Shift+X) and install **SQL Server (mssql)** from Microsoft.
2. Select the **SQL Server** icon in the left bar, then **Add Connection**.
3. Fill in: server `localhost\SQLEXPRESS`, authentication **Windows Authentication** (it may say **Integrated**), and tick **Trust server certificate**. Select **Connect**.

Check it: the connection appears in the SQL Server panel. Open a new query, run `SELECT @@VERSION;`, and the result starts with `Microsoft SQL Server 2025`.

If either tool says **The certificate chain was issued by an authority that is not trusted**, tick **Trust server certificate** and connect again. Your own laptop's SQL Server uses a certificate it made itself, so this is expected.

## Step 18: `sqlcmd`, and the connection test

`sqlcmd` runs a `.sql` file from Git Bash and prints the result as text, which you paste into your evidence. The course uses the modern version (written in Go). Install it in **PowerShell**:

```powershell
winget install sqlcmd
```

Close every terminal and VS Code, then open a Git Bash terminal in VS Code. Check the version:

```bash
sqlcmd --version
```

You see `Version: v1.` and more numbers. If you see an error about `--version` instead, Git Bash found the older sqlcmd that SQL Server installs with it: that one works too, but add `-C` to the commands below.

Now the connection test:

```bash
sqlcmd -S localhost\\SQLEXPRESS -E -Q "SELECT @@VERSION"
```

In Git Bash a backslash in an argument is typed twice, as here. `-E` means Windows authentication: no password.
You see a line of dashes, then `Microsoft SQL Server 2025 (RTM` and more, and a line with `Express Edition (64-bit) on Windows`.

- `Login timeout expired` or `server was not found`: check in `services.msc` that **SQL Server (SQLEXPRESS)** is **Running** (right-click it, **Start**). Then try `sqlcmd -S lpc:localhost\\SQLEXPRESS -E -Q "SELECT @@VERSION"`, which forces a local connection. If it happens only with `-d shopquery`, turn AUTO_CLOSE off (below).
- `certificate chain was issued by an authority that is not trusted`: add `-C` after `-E`.

The course's scripted runs look like this (P3 and later, from your `shopquery/` folder; a task gives the exact line). The first file creates the database, so it runs without `-d shopquery`; every later file runs inside it:

```bash
sqlcmd -S localhost\\SQLEXPRESS -E -W -s "|" -i warehouse/01_create_database.sql
sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/02_stage.sql
```

Once `01_create_database.sql` has made `shopquery` (P3, its first build task), turn AUTO_CLOSE off. Do it again after every `DROP DATABASE shopquery` and rebuild (P3's wrap-up task), because a new database starts with it on: `sqlcmd -S localhost\\SQLEXPRESS -E -Q "ALTER DATABASE shopquery SET AUTO_CLOSE OFF"`. Express creates databases with AUTO_CLOSE on, so `shopquery` closes when no one uses it and reopens at the next login; on a laptop short of memory that reopening can take so long that the login fails with `Login timeout expired`.

# Laptops with 8 GB

8 GB is enough for the course if you work this way:

- **Close Excel before a large refresh in Power BI Desktop**, and close browser tabs you do not need. Each program holds its own copy of the data in memory.
- **One heavy program at a time.** SQL Server Express uses at most about 1.4 GB for its data cache. When you are not using SQL Server (after P4), you can stop it: in `services.msc`, right-click **SQL Server (SQLEXPRESS)** and select **Stop**. Start it again when a task needs it.
- **P13 (week 22)** builds SalesBoard at 10 million rows. On an 8 GB laptop use the smaller profile: `--profile 8gb` makes 2 million rows. The P13 briefs accept either; say which one you used.
- **Keep 20 GB of disk free.** Power BI's cache and SQL Server's files grow while you work. `df -h /c` in Git Bash shows the free space on C:.
- **Restart the laptop once a day** during weeks with Power BI work. It frees memory that closed programs did not give back.
- Task Manager (Ctrl+Shift+Esc), **Memory** column, shows which program uses the most memory.

# Final check

Run these at the end of week 2, and the SQL Server rows in week 9. Compare with the "You see" column.

| Command or action | You see |
|---|---|
| Excel: File > Account > About Excel | Microsoft 365, Excel 2024 or Excel 2021 |
| Power BI Desktop: Help > About | `Version: 2.` and more |
| `git --version` | `git version 2.` and more |
| `git config --get core.longpaths` | `true` |
| `cd /c/pbi/<your repository> && pwd -W` | `C:/pbi/<your repository>` |
| `uv run --no-project python --version` | `Python 3.12.` and more |
| `duckdb --version` | `v2.0.` and more |
| `ls ~/pbi-kit` | `README.md`, `VERSIONS.md` and the kit folders |
| `ls -d ~/pbi-data` | `/c/Users/<your name>/pbi-data` |
| The two Step 14 tests | `OK` and a version, then `project OK` |
| Week 9: `sqlcmd -S localhost\\SQLEXPRESS -E -Q "SELECT @@VERSION"` | `Microsoft SQL Server 2025` and `Express Edition` |

# If something goes wrong

| What you see | What to do |
|---|---|
| `uv`, `code`, `duckdb` or `sqlcmd` is not recognised | The terminal was open before the install. Close every terminal and VS Code, then open them again. For `duckdb`, run `uv tool update-shell` first |
| `uv run python --version` shows another version | Run `uv python pin 3.12` in the project, delete `.venv`, then run the command again |
| `UnicodeEncodeError` and `charmap` | Do Step 9, then reopen VS Code |
| `An Application Control policy has blocked this file` | Do Step 14 |
| VS Code shows no **Run Cell** above `# %%` | Install the Jupyter extension (Step 10), then reopen the file. When VS Code asks for a kernel, choose your project's `.venv`, and let it install `ipykernel` |
| Excel opens a CSV with the dates or the `£` sign wrong | Do not double-click the file. Use **Data > From Text/CSV**, choose the file origin **65001: Unicode (UTF-8)**, and check the preview |
| Power BI Desktop: a dialog box has no OK button, or black areas | Step 15 (100 % scaling); for black areas, the "blurry apps" fix in Step 4 |
| Power BI Desktop fails to save a project | A path is too long or the folder is in OneDrive: see [`power-bi-project.md`](power-bi-project.md) |
| SSMS: `The certificate chain was issued by an authority that is not trusted` | Tick **Trust server certificate** (Step 17) |
| `sqlcmd`: `Login timeout expired` | Start the SQL Server (SQLEXPRESS) service (Step 18) |
