# Coding agents in the capstone: set one up and use it safely

A **coding agent** is an AI tool that reads your project, edits files and runs commands for you.
The course allows one **only in capstone 3 and capstone 4 (weeks 26 to 28)**, after the card "Working with an AI agent on analysis". Before that, chat AI may help you learn (and goes in your `AI_LOG.md`), but you write the queries, measures and code.

Four rules come with it:

- You must be able to explain **every line** the agent wrote, at your Friday demo, at the final defence and in any interview. If you cannot explain a line, do not keep it.
- **The agent works from a written spec, one small change at a time**, and you check every change yourself.
- **The agent never changes your Power BI model without a measure test.** It writes a measure into a `.dax` file; you add it in Power BI Desktop and prove its number a second way before you keep it.
- Log every agent change in `capstone/AGENT_LOG.md` (see the end of this page).

Concept checks, Explain-it answers, the timed tests, the mock interviews and gate answers are always given **without** AI.

## Which agent, and what it costs

You never need a paid plan. Use a free agent, or one your centre gives you. Checked on 25 November 2026:

| Agent | Where it runs | Cost for you | Good to know |
|---|---|---|---|
| **GitHub Copilot, agent mode** | Inside VS Code | **Copilot Free** includes agent mode, with a monthly allowance of GitHub AI Credits. Verified students get **Copilot Student** free through GitHub Education. You do not need Copilot Pro | The easiest start: it is built into VS Code, which you already use |
| **Claude Code** | Git Bash or VS Code | Needs a paid Claude plan or an Anthropic Console account; the free Claude plan does not include it | Use it only if your centre gives you a seat |

Another agent is fine if your mentor names it, it is free or centre-provided, and it installs without Node.js (the course does not install Node.js).

### Copilot Student (optional, free)

1. Sign in to GitHub and open https://github.com/settings/education/benefits.
2. Apply as a student. GitHub asks for proof that you study, such as your college email address or student identity card. GitHub checks every month that you are still a student.
3. When you are approved, open the benefits page again and activate **Copilot Student**. GitHub's page says the benefit "can take several days to finish applying after verification".

Until then, Copilot Free works with a smaller allowance. GitHub's own advice: "If only paid options appear, do not complete a purchase."

## Install and sign in

### GitHub Copilot in VS Code

1. In VS Code, select the **Accounts** icon (bottom left) and sign in with GitHub.
2. Open the Chat view with Ctrl+Alt+I. VS Code sets up Copilot the first time.
3. In the Chat view, choose the **Agent** mode.

Check it: open your course repository's capstone folder and ask "Which files are in this folder?". The agent lists them.

### Claude Code (only with a centre seat)

Install it in **PowerShell** with Anthropic's installer (no Node.js, no administrator rights):

```powershell
irm https://claude.ai/install.ps1 | iex
```

Open a new Git Bash terminal in VS Code, in your course repository, and start it with `claude`. It opens your browser to sign in with the account your centre gave you. It runs its commands in Git Bash, because Git for Windows is installed.

Check it: `claude --version` prints a version number.

## What an agent may do in an analysis project

Give it one of these, from a written spec, one at a time:

| The agent may | Example spec | You check it with |
|---|---|---|
| Write a SQL query | "Write `capstone/sql/q07_repeat_rate.sql`: the share of customers with a second order within 90 days, by first-order month, from `dw.fact_sales`. T-SQL, keywords in upper case, the header comment. Change no other file." | Run it yourself (`sqlcmd … -i` or DuckDB) and check one month by hand |
| Write a DAX measure | "Add the measure `Repeat Rate` to `capstone/<product>/measures/customers.dax` as `DEFINE MEASURE` with an `EVALUATE` by month. Use the existing `Customers` measure. Change no other file." | Add it in Power BI Desktop, run the `EVALUATE` in DAX query view, and compare with the SQL result: the **measure test** |
| Write a Python function | "Add `cohort_table(orders)` to `capstone/<product>/<package>/cohorts.py`: one row per first-order month, one column per month since. Add a test with 6 hand-made rows whose answer I give below." | `uv run python -m pytest -q` and read the test's numbers yourself |
| Write a test from a spec | "Add `tests/test_cleaning.py`: `clean_orders` must drop cancelled invoices (`invoice_no` starts with `C`) and keep zero-price rows. Here are 5 rows and the expected 3." | Run it; break the function on purpose and check that the test fails |
| Explain or review | "Explain what this query does line by line" or "List what could make this measure wrong under a country filter" | Read the answer against the code; it is advice, not a change |

What an agent must **not** do:

- **Change the Power BI model directly**: no edits to `.tmdl`, PBIR `.json`, `.pbip` or `.pbism` files. You make model changes in Power BI Desktop, from a `.dax` or `.pq` file the agent wrote, and only after the measure test passes.
- Make up data, change a number in your evidence, or "fix" a check so that it passes.
- Read, copy or upload data from `~/pbi-data/` or any real personal data. Give it column names and a few made-up rows instead.
- Install packages, change `pyproject.toml` or `uv.lock`, or touch files outside the brief, unless the spec says so.
- See a password or a connection string with a password. (The course's products need none.)

## The safe loop: spec, plan, small diff, review, test

Follow these steps for every change.

1. **Commit first.** Start from a clean `git status`, so you can always go back.
2. **Write the spec** in `capstone/agent-brief.md`: one change, the files the agent may change, the check that proves it works, and "no new packages". Use the examples above.
3. **Ask for a plan only:** "Read capstone/agent-brief.md and reply with a plan. Do not change any files yet."
   - Copilot: choose the **Plan** agent in the Chat view if it is offered, or say "plan only", then switch to **Agent** to carry it out.
   - Claude Code: switch to plan mode with Shift+Tab.
4. **Check the plan.** It must name the files you expect and a check. Correct what is wrong before you approve it.
5. **Let the agent make the change.** Keep it small enough to read in one sitting: one query, one measure, one function and its test.
6. **Read the diff:** `git diff --stat`, then `git diff`. Read every changed line and explain it to yourself; look up what you cannot explain.
7. **Run the checks yourself** and never trust the agent's report that they pass:
   - SQL: `sqlcmd -S localhost\\SQLEXPRESS -E -d <database> -i <file>.sql -W -s "|"`, or `duckdb <file>.duckdb -markdown -c ".read <file>.sql"`, then check one row by hand;
   - DAX: paste the `.dax` file into DAX query view, run it, and compare the number with SQL or Python (**the measure test**); only then add the measure to the model and save the project;
   - Python: `uv run python -m pytest -q`, and `uv run ruff check`.
8. **Keep or undo.** Commit what you keep. Undo the rest with `git restore <file>` (or `git restore .` for everything) and delete any new files you do not want.
9. **Log it** in `capstone/AGENT_LOG.md`.

## Rules that keep you safe

- **Approve each command.** Keep the agent in its default mode, where it asks before it runs a command or edits a file. Never switch on a mode that approves everything: one command can drop a table.
- **Watch for weaker checks.** If the agent changed a test, a data check or an expected number so that it passes, restore the real check and reject the change.
- **Stay in scope.** If the agent changes files outside the spec, reject the change and add "change only these files" to the spec.
- **Check every new package.** Agents sometimes invent package names, and attackers publish look-alike names. Before you accept one, find it on https://pypi.org/ under that exact name.
- **Mind your data on free plans.** Your prompts and code may be used to train AI models. On GitHub, open **Settings**, then **Copilot**, and turn off the setting that allows GitHub to use your data for AI model training.
- **Undo has limits.** Undo in the editor puts files back, but a command the agent already ran (a `DROP TABLE`, an `rm`) stays done. That is why you commit first and approve each command.

## `capstone/AGENT_LOG.md`: one entry for each agent change

Keep one log in `capstone/AGENT_LOG.md`, and add an entry for every change an agent made. Each entry has six parts:

| Part | What you write |
|---|---|
| **Brief** | The change you asked for, or a link to `agent-brief.md` |
| **Plan** | The agent's plan in two or three lines, and what you changed in it |
| **Diff** | The `git diff --stat` output: which files changed, and how many lines |
| **Kept** | The parts you accepted, and why |
| **Rejected** | The parts you undid or asked the agent to redo, and why |
| **Tested** | The check you ran yourself, and its result (the last lines, or the two numbers you compared) |

An example entry:

```markdown
## 2026-12-21: Repeat Rate measure

- **Brief:** capstone/agent-brief.md: add `Repeat Rate` to `measures/customers.dax` (customers with a second order within 90 days divided by `Customers`), with an `EVALUATE` by first-order month; change only that file.
- **Plan:** a measure with a variable for the customers' first order date and a `CALCULATE` over orders within 90 days. I asked it to reuse `Customers` instead of `DISTINCTCOUNT`, as the spec said.
- **Diff:** 1 file changed, 18 insertions(+).
- **Kept:** the measure and its `EVALUATE`; I checked that the 90-day window starts the day after the first order.
- **Rejected:** the agent also edited `SalesBoard.SemanticModel/definition/tables/Sales.tmdl` to add the measure; outside the spec, so I undid it with `git restore` and added the measure in Power BI Desktop myself.
- **Tested:** DAX query view gave 31.4 % for March 2011; `sql/q07_repeat_rate.sql` gave 31.4 % (412 of 1,312 customers). Saved the project, committed both.
```

A log where nothing was ever rejected usually means the diffs were not read. Your mentor asks about your log at each Friday demo and at the final defence.

## Official guides (checked 25 November 2026)

- Plans for GitHub Copilot (GitHub Docs): https://docs.github.com/en/copilot/get-started/plans
- Set up Copilot Student (GitHub Docs): https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students
- Agents in VS Code (Visual Studio Code docs): https://code.visualstudio.com/docs/agents/overview
- Set up Claude Code (Anthropic): https://code.claude.com/docs/en/setup
- Best practices for Claude Code (Anthropic): https://code.claude.com/docs/en/best-practices
