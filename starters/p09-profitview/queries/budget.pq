// What: the monthly budget, one row per month, account group and cost centre
// Task: 7
// Query name in Power BI: Budget
// Reads: budget.csv through DataFolder
// Ends with these columns and types:
//   month             Text        (YYYY-MM)
//   account_group_id  Text        (a level-3 account group, never an account)
//   cost_centre_id    Text
//   amount            Fixed decimal number (Currency.Type), the same signs as the ledger
//   Month Start       Date        (the first day of month: the column Budget relates to Date on)
// Delete the automatic Changed Type step first.
// TODO(task 7): paste the M of Budget from Advanced Editor here.
