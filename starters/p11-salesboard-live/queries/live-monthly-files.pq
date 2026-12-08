// What: the query Monthly Files of SalesBoardLive, reading the kit release salesboard-monthly from the web
// Task: P11 task 11 (steps 4 to 7). Copy the whole M from Advanced Editor over these lines when it works.
// Parameters: ReleasePath (Text, from the release section of ~/pbi-kit/data/retail/README.md),
//             RangeStart and RangeEnd (Date/Time). Query fnReadMonth is P4's queries/fnreadmonth.pq, unchanged.
// Keep "https://github.com" fixed in both Web.Contents calls and put the rest in RelativePath,
// so the service sees one fixed address and can refresh with no gateway.
//
// The steps, in order:
//   1. Manifest: read files.csv from the release (columns file, month_start, lines); first row as headers.
//   2. month_start as Date/Time.
//   3. Month filter: keep the files with month_start >= RangeStart and < RangeEnd (before any month file downloads).
//   4. Data: a custom column that reads each file from the release and passes it to fnReadMonth.
//   5. Expand Data's eight columns.
//   6. Row filter: keep InvoiceDate >= RangeStart and < RangeEnd.
//   7. Loaded At: a Date/Time column with one value for the whole refresh, from a Now step made once in the let.
// The column file stays in the table: the Refresh check page shows one row per file.

// TODO(task 11): steps 1 and 2.
// TODO(task 11): step 3, the month filter.
// TODO(task 11): steps 4 and 5.
// TODO(task 11): step 6, the row filter.
// TODO(task 11): step 7, the Now step and Loaded At.
