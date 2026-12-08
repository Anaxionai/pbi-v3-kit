# SalesBoard report Guided starter (P6)

An **add-on** for your own `salesboard/` folder from P5. It adds the new P6 files at their places: the wireframe and usability headings, a theme skeleton with the `$schema` line, and three stubs (`tests/executive.dax`, `sql/check_customer.sql`, `measures/parameters.dax`). It replaces none of your files.

It holds **no data, no Power BI project and no answers**. You still build every page, choose every chart and colour, write every query and fill every heading.

## Copy it in (task 8)

First copy your own `salesboard/` folder forward with the `tar` line in task 8. Then, in Git Bash, inside task 8's folder:

```bash
cp -rn ~/pbi-kit/starters/p06-salesboard-report/. salesboard/
```

`-n` never overwrites a file you have, and `/.` copies the starter's contents into your folder. This note arrives as `salesboard/STARTER-p06.md`; delete it when you no longer need it. From task 9 on, copy your own `salesboard/` folder forward as each brief says. Never copy the starter again: it would bring back empty files.

## What is included

| Path | What it is |
|---|---|
| `wireframe.md` | Task 8: Q1 to Q5, the questions-to-measures table (Q2 and Q5 already carry the `Unknown` filter), the empty page grid and the other headings |
| `theme/salesboard-theme.json` | Task 9: a valid theme that imports, with the `$schema` line, `"name": "SalesBoard"` and every key the task asks for. Every colour is the placeholder `#999999`, which fails the contrast checks, and `dataColors` has one colour, not six |
| `tests/executive.dax` | Task 10: the card query for fiscal year 2012 with one column solved (`Orders`) to copy the style from |
| `sql/check_customer.sql` | Task 11: the T-SQL check with `-- What:` and `-- Task:` lines and no statement |
| `measures/parameters.dax` | Task 12: where the `Measure Choice` DAX and its query go |
| `usability.md` | Task 14: the answer key and tester tables, the five questions, and every heading |

`report.md`, `model.md`, `measures/targets.dax` and `README.md` are not in the starter: you have them from P4 and P5, and P6 adds to them. The lines to add are below. `evidence.md`, `AI_LOG.md` and `EXPLAIN.md` sit in each task's folder, next to `salesboard/`.

## Lines to add to your own files

**`report.md`** (tasks 9 to 13). Add these headings after your P4 `## Overview` section, and fill each in its task:

```markdown
## Theme
<!-- TODO(task 9): each colour, where it is used, its contrast ratio with the background, pass or fail. -->

## Page: Executive
<!-- TODO(task 10): the question, then each visual with its type, measures, filters (the `Unknown` filter on the country chart and the top 10 table), size and position. -->

## Page: Customer
<!-- TODO(task 11): the drillthrough field and each visual. -->

## Page: Country tooltip
<!-- TODO(task 11): the tooltip field and each visual. -->

## Interactions
<!-- TODO(task 11): the synced slicer and each interaction you changed, with a reason. -->

## Bookmarks and buttons
<!-- TODO(task 12): each bookmark with its Data, Display and Current page settings; each button and what it runs. -->

## Field parameter
<!-- TODO(task 12): the Measure Choice table, its measures and where it is used. -->

## Accessibility
<!-- TODO(task 13): each visual's alt text and tab position, on Executive and Customer. -->

## Phone layout
<!-- TODO(task 13): each page's visuals, top to bottom. -->
```

**`theme/salesboard-theme.json`** (task 9). JSON holds no comments, so its TODO is here: `TODO(task 9)`: six data colours, `foreground`, `tableAccent`, `good`, `neutral`, `bad` and the four text classes' sizes and colours, each checked for contrast. Keep the `$schema` line and the name.

**`measures/targets.dax`** (task 10). Inside the `DEFINE` block, after `Revenue vs Target`:

```text
    // TODO(task 10): MEASURE Sales[Target Colour] (Folder: Targets), with your format and folder comment above it:
    //   the theme name "bad" when revenue is under target, "good" otherwise.
```

**`model.md`** (task 12). Add at the end:

```markdown
## Field parameter
<!-- TODO(task 12): the Measure Choice table: a field parameter table with no relationships. -->
```

**`README.md`** (task 15, the wrap-up). Add a section with this heading; the brief says what goes in it:

```markdown
## P6: the report
```

## Open and run it

- **Theme:** open the file in VS Code; the `$schema` line lets it check every key (Ctrl+Space inside the braces lists them). Import it in Power BI Desktop with Design > Import theme.
- **DAX files:** open DAX query view, paste the whole file, select **Run**. `tests/executive.dax` runs as shipped and shows `Orders` for fiscal year 2012.
- **SQL file:** from the task folder, `sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -i salesboard/sql/check_customer.sql -W -s "|"`. In Git Bash the backslash is typed twice.

## Every TODO

| Task | Files |
|---|---|
| 8 | `wireframe.md` (every heading) |
| 9 | `theme/salesboard-theme.json` (the line above), `report.md` `## Theme` |
| 10 | `tests/executive.dax`, `measures/targets.dax` (`Target Colour`), `report.md` `## Page: Executive` |
| 11 | `sql/check_customer.sql`, `report.md` `## Page: Customer`, `## Page: Country tooltip`, `## Interactions` |
| 12 | `measures/parameters.dax`, `report.md` `## Bookmarks and buttons`, `## Field parameter`, `model.md` `## Field parameter` |
| 13 | `report.md` `## Accessibility`, `## Phone layout` |
| 14 | `usability.md` (every heading) |
| 15 | none: `README.md` is yours (the heading above) |

Task 7, the concept check, has no file here: it is `concept-check.md` in its own task folder.

## What you still do yourself

Everything a task grades: the pages, visuals, sizes and positions in Power BI Desktop, the palette and its contrast ratios, the filters, the drillthrough, the tooltip page, bookmarks and buttons, the field parameter, alt text, tab order and phone layouts, the usability test with two classmates, and every number in `evidence.md`. Every number must match your own warehouse, your own targets and your own SQL.
