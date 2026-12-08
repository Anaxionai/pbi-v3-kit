// What: the M of the four queries of the Dataflow Gen2 df_ledger_silver, one block per query
// Task: P12 task 8 (step 7: copy each query's M from Advanced editor under its comment line)
// Each query writes a lakehouse table of the same name: Add data destination > Lakehouse > New table, update method Replace.
// Read the bronze folders as folders (Combine files), so a new file in the folder joins with no change.
// Desktop-only route: this file stays as it is; silver() in local-lake/build_layers.py does the same work.

// silver_ledger
// Read from: Files/ledger (combine every file). Columns at the end, in this order, with these types:
//   source_file Text (the file name kept from the combine, 2024-04.csv), line_id Whole number, journal_id Text,
//   posting_date Date, entered_date Date, account_id Text, cost_centre_id Text,
//   amount Fixed decimal number (Currency.Type, not Decimal number), description Text
// TODO(task 8): the M of silver_ledger.

// silver_budget
// Read from: Files/budget (combine every file, so budget-2026-04.csv joins in task 11). Columns at the end:
//   month Text (2024-04), account_group_id Text, cost_centre_id Text, amount Fixed decimal number,
//   month_start Date (the first day of month)
// TODO(task 8): the M of silver_budget.

// silver_accounts
// Read from: Files/reference/chart_of_accounts.csv. Columns at the end:
//   account_id Text, account_name Text, parent_id Text (empty text replaced by null, as in P9),
//   account_type Text, sign Whole number, level Whole number, sort_order Whole number
// TODO(task 8): the M of silver_accounts.

// silver_cost_centres
// Read from: Files/reference/cost_centres.csv. Columns at the end: every column of the file; ids Text.
// TODO(task 8): the M of silver_cost_centres.
