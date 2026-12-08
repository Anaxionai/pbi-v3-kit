// What: a test query whose every step must fold to SQL Server; never loaded
// Task: P4 task 9
// Query name in Power BI: Folding Test
// Reads: the query Sales (Reference)
// Steps in this order: Choose columns (date_key, amount, is_cancellation), filter out cancellations,
// Group by date_key (lines, amount), sort date_key descending, Keep top rows 10. Enable load cleared.
// TODO(task 9): paste the M of Folding Test from Advanced Editor here, with Keep top rows.
