# Power BI projects: save a report as text and commit it

From P4 (week 10), every report you build (SalesBoard, ProfitView, your capstone) is saved as a **Power BI project** instead of a single `.pbix` file. A project is a folder of plain text files: Git can show what changed line by line, a reviewer can read your model and measures, and two people can work on one report.

This page says how to save a project, what each file holds, what to commit, and the three things that break projects on Windows: long paths, line endings and OneDrive.
Facts checked on Microsoft Learn on 25 November 2026; the pages are listed at the end.

## Save a report as a project

1. Open your report in Power BI Desktop.
2. Select **File**, then **Save as**.
3. Go to your product folder inside your task folder, for example `C:\pbi\<your repository>\…\<task folder>\salesboard\`.
4. In **Save as type**, choose **Power BI project files (*.pbip)**.
5. Type the name the brief gives, for example `SalesBoard`, and select **Save**.

The title bar now shows the project's name. Select the title to see where the project's files are.

From now on, open the report by double-clicking `SalesBoard.pbip` (or **File > Open** and the `.pbip` file), and save it with **File > Save** (Ctrl+S). Never save it back to a `.pbix`.

**Check the format once**, after your first save, in Git Bash in the task folder:

```bash
ls salesboard/SalesBoard.SemanticModel salesboard/SalesBoard.Report
```

You see a `definition` folder in both. If `SalesBoard.SemanticModel` has a file `model.bim` and no `definition` folder, or if **Save as type** had no Power BI project option, your Power BI Desktop is old or has the project format switched off: update it from the Microsoft Store, then look in **File > Options and settings > Options > Preview features** for the Power BI project and TMDL options, turn them on, restart Power BI Desktop and save again. Tell your mentor what you found.

## What the project contains

For a report saved as `SalesBoard`:

```text
salesboard/
  SalesBoard.pbip                  a short pointer that opens the report and its model
  .gitignore                       written by Power BI Desktop only if none exists (yours does)
  SalesBoard.Report/               the report: pages, visuals, filters, bookmarks, theme
    definition.pbir                which model the report uses (a relative path)
    definition/                    the report as text, one JSON file per page and per visual
      report.json  version.json
      pages/pages.json
      pages/<page id>/page.json
      pages/<page id>/visuals/<visual id>/visual.json
      bookmarks/                   (if you have bookmarks)
    StaticResources/               your theme JSON and images
    .pbi/localSettings.json        your own settings on this laptop (ignored)
  SalesBoard.SemanticModel/        the model: tables, columns, measures, relationships
    definition.pbism               the model's settings and format version
    definition/                    the model as text (TMDL)
      database.tmdl  model.tmdl  relationships.tmdl  expressions.tmdl
      tables/<table>.tmdl          one file per table: columns, measures, its Power Query
      roles/<role>.tmdl            row-level security roles (P11)
    diagramLayout.json             the model diagram's layout
    DAXQueries/                    your saved DAX query view tabs, if any
    .pbi/editorSettings.json       editor settings, shared
    .pbi/unappliedChanges.json     Power Query edits you saved with "Apply later", if any
    .pbi/localSettings.json        your own settings on this laptop (ignored)
    .pbi/cache.abf                 a copy of the model's data (ignored)
```

Where to look for what:

| You want to see | Look in |
|---|---|
| A measure's DAX | `SalesBoard.SemanticModel/definition/tables/<table>.tmdl`, the `measure` lines |
| A query's M code | the `partition … = m` block in the table's `.tmdl`; parameters such as `DataFolder` in `definition/expressions.tmdl` |
| Relationships | `SalesBoard.SemanticModel/definition/relationships.tmdl` |
| Row-level security roles | `SalesBoard.SemanticModel/definition/roles/` |
| A page, a visual and its fields | `SalesBoard.Report/definition/pages/…/page.json` and `visual.json` |
| The theme | `SalesBoard.Report/StaticResources/RegisteredResources/<theme>.json` |

Page and visual folders are named with 20-character ids such as `90c2e07d8e84e7d5c026`. To find one, turn on **File > Options and settings > Options > Report settings > Copy object names when right clicking on report objects**; then right-click a visual, select **Copy object name**, and search for it in VS Code.

**Do not edit these files by hand**, except when a brief tells you exactly what to change (the P6 theme, the P13 Tabular Editor task). A broken file can stop Power BI Desktop from opening the project. Make every change in Power BI Desktop.

Some report files store data values: a filter on `Country = "France"` saves the word `France` in `visual.json`. That is fine for the course data; never build a committed report on real personal data.

## What you commit, and what Git leaves out

Your course repository has the kit's `.gitignore` and `.gitattributes` since Launchpad task 28 ([`windows.md`](windows.md), Step 12). With them:

| Committed | Left out by `.gitignore` |
|---|---|
| `*.pbip`, everything in `*.Report/` and `*.SemanticModel/` except the two files on the right | `**/.pbi/localSettings.json` (your laptop's settings) |
| `.pbi/editorSettings.json`, `.pbi/unappliedChanges.json`, `DAXQueries/` | `**/.pbi/cache.abf` (the data: often tens of MB, and data never goes into Git) |
| Your text evidence beside the project (below) | `*.pbix`, `*.pbit`, every `data/` folder, `*.parquet`, `*.duckdb` |

These two `.pbi` lines are the ones Power BI Desktop itself writes when it creates a `.gitignore`. Because your repository already has one, Desktop does not write its own.

Check before every commit, in the task folder:

```bash
git status --short
git check-ignore -v salesboard/SalesBoard.SemanticModel/.pbi/cache.abf
```

`git status` lists only text files (`.pbip`, `.pbir`, `.pbism`, `.json`, `.tmdl`, `.md`, `.dax`, `.pq`, `.sql`). The second command prints `.gitignore:` with a line number, `**/.pbi/cache.abf` and the file's path. If `cache.abf` or a `.pbix` appears in `git status`, your `.gitignore` is missing: copy it again from `~/pbi-kit`.

## The 260-character path limit

Windows refuses a file path longer than 260 characters unless long paths are switched on, which needs an administrator and is off on most laptops. A project's deepest files sit about 90 characters below the product folder (`salesboard/SalesBoard.Report/definition/pages/<id>/visuals/<id>/visual.json`), and a long table name makes a `.tmdl` path longer. If any path passes the limit, **Power BI Desktop fails to save** the project. Microsoft's advice: put the project in a short folder. That is why your course repository lives in `C:\pbi\`.

Check it once, in P4, after your first save. In Git Bash, in the task folder:

```bash
find salesboard -type f | awk '{ print length($0) }' | sort -n | tail -1
pwd -W | awk '{ print length($0) + 1 }'
```

The first number is the longest path inside the product folder. The second is the length of the task folder's own path (`C:/pbi/…/<task folder>/`). **Their sum must stay under 260.** Or in one line:

```bash
echo $(( $(pwd -W | wc -c) + $(find salesboard -type f | awk '{ print length($0) }' | sort -n | tail -1) ))
```

It prints the full length of your longest file path, for example `181`.

If it is 240 or more, or a save fails with a message about a path or a file that cannot be written:

- Make sure the repository is in `C:\pbi\` and not in `C:\Users\<your name>\OneDrive\Documents\…` ([`windows.md`](windows.md), Step 7).
- Use the short table and page names the brief gives.
- Ask your mentor; never rename the module or task folders the portal made.

`git config --global core.longpaths true` (Launchpad task 28) lets Git itself work with long paths. It does not help Power BI Desktop: only a short folder does.

## Line endings: why `eol=lf` is safe with Power BI Desktop

Power BI Desktop writes its project files with Windows line endings (CRLF). Microsoft's projects page says so and advises configuring Git's line-ending handling, so that diffs do not fill with line-ending changes. The kit's `.gitattributes` does that for every text file:

```text
* text=auto eol=lf
```

What happens:

1. Desktop saves `Sales.tmdl` with CRLF.
2. `git add` stores it with LF. Git prints `warning: in the working copy of '…Sales.tmdl', CRLF will be replaced by LF the next time Git touches it`. This warning is expected and harmless.
3. Git compares files after this conversion, so a file Desktop rewrote with CRLF but did not change shows **no** change in `git status`. Only lines you really changed appear in `git diff`.
4. When Git writes the files to a laptop (a clone, a checkout, a copy-forward from a commit), they get LF. Power BI Desktop opens them and writes CRLF again the next time it saves, and step 2 repeats.

The course team checked steps 2 and 3 with Git 2.56 on 25 November 2026 (with `core.autocrlf` set to `true`, the Git for Windows default, as well): the stored file had LF, a CRLF rewrite showed no change, and a one-line edit showed one changed line. Your mentors also open a project checked out with LF in Power BI Desktop before each cohort starts. If it ever fails, tell your mentor at once: the fix is one line in `.gitattributes`, not a change to your work.

Do not change the line-ending settings, and do not run tools that convert files to CRLF. If you edit a project file by hand (only when a brief says so), save it as **UTF-8 without BOM**, which is VS Code's default (`UTF-8` in the status bar).

## Never save a project to OneDrive

Power BI Desktop cannot save a project to OneDrive or SharePoint. A project saved into a folder that OneDrive syncs (Windows often syncs `Documents` and `Desktop`) can fail to save while OneDrive is copying files. Keep every project in `C:\pbi\…`, which OneDrive does not touch.

## Copy a project forward to the next task

Each later task copies your product folder from the task before it. The kit's line skips the data cache and your local settings on purpose:

```bash
tar -C ../<that task folder> --exclude=.venv --exclude=cache.abf --exclude=localSettings.json -cf - salesboard | tar -xf -
```

The brief gives the exact folder. Then:

1. Open `salesboard/SalesBoard.pbip` in the new task folder. The report opens with the full model, pages and measures, but **no data**: the cache stayed behind. Visuals may be empty or show an error until you refresh.
2. Select **Home**, then **Refresh**. Power BI loads the data again from `~/pbi-data/` (through `DataFolder`) and from SQL Server. When the refresh finishes, the visuals show numbers again.
3. Save (Ctrl+S). Desktop writes a new `cache.abf`, which Git ignores.

Why leave the cache behind: it is a copy of the data, it can be tens of MB, and the data must always come from its source, so a reviewer sees the same numbers you see.

If the refresh fails, read the error: a wrong `DataFolder` (another student's path, or a folder that moved) is the usual cause. Fix it in **Home > Transform data > Edit parameters**, then refresh again.

## The text evidence that goes beside the project

Until the course says otherwise, the portal's reviewer (AxReview) cannot read `.tmdl`, `.pbir`, `.pbism` or `.pbip` files, so every Power BI task also keeps its evidence as text files beside the project. The brief names the exact files; the pattern is:

| What | Text evidence, in the product folder or task folder |
|---|---|
| Measures | `salesboard/measures/<group>.dax`: each measure as `DEFINE MEASURE '<Table>'[<Name>] = …` with an `EVALUATE` that shows it, so it runs in DAX query view |
| Power Query | `salesboard/queries/<query>.pq`: the M of each query, copied from **Advanced Editor** |
| The model | `salesboard/model.md`: tables and grain, a Mermaid `erDiagram`, each relationship with cardinality, direction and whether it is active, the date table, hidden columns |
| The report | `salesboard/report.md`: per page the question it answers, each visual with its fields and measures, filters, interactions, bookmarks, the phone layout |
| Results | `evidence.md` in the task folder: DAX query view results, row counts and Performance Analyzer numbers, pasted as text |
| Security and refresh (P11) | `salesboard/rls.md` and `salesboard/refresh.md`: role DAX, test results, refresh errors as text |

When a step changes a measure, also update its `.dax` file; when it changes a query, its `.pq` file; when it changes the model, `model.md`. Then save the project, and commit the project and the text files together.

## Sources (Microsoft Learn, read 25 November 2026)

- Power BI Desktop projects (PBIP), updated 23 November 2026: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview
- Power BI Desktop project report folder, updated 23 November 2026: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report
- Power BI Desktop project semantic model folder, updated 23 November 2026: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset
- Edit PBIP files outside Power BI Desktop: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-external-editing
- Tabular Model Definition Language (TMDL): https://learn.microsoft.com/en-us/analysis-services/tmdl/tmdl-overview
- Git's `gitattributes` (the `text` and `eol` attributes): https://git-scm.com/docs/gitattributes
- GitHub Docs, configuring Git to handle line endings: https://docs.github.com/en/get-started/git-basics/configuring-git-to-handle-line-endings
