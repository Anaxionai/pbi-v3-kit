// What: the chart of accounts, all 88 rows of the four-level tree
// Task: 7
// Query name in Power BI: Account
// Reads: chart_of_accounts.csv through DataFolder
// Ends with these columns and types:
//   account_id    Text
//   account_name  Text
//   parent_id     Text, and null (not empty text) on the PL row, or PATH fails in task 8
//   account_type  Text
//   sign          Whole number
//   level         Whole number
//   sort_order    Whole number
// Delete the automatic Changed Type step first.
// TODO(task 7): paste the M of Account from Advanced Editor here.
