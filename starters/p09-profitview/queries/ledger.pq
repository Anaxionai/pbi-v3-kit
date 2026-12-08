// What: the general ledger, one row per ledger line
// Task: 7
// Query name in Power BI: Ledger
// Reads: gl_lines.csv through DataFolder
// Ends with these columns and types (the data README has what each column holds):
//   line_id         Whole number
//   journal_id      Text
//   posting_date    Date        (the P&L counts each line on this date)
//   entered_date    Date
//   account_id      Text        (a level-4 account)
//   cost_centre_id  Text
//   amount          Fixed decimal number (Currency.Type in the M), never Decimal number
//   description     Text
// Delete the automatic Changed Type step first: it guesses the ids as numbers and amount as a float.
// TODO(task 7): paste the M of Ledger from Advanced Editor here.
