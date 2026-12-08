// What: the query Sales of the scale copy, reading every Parquet part of fact_sales
// Task: P13 task 7 (step 6: the source; step 8: copy the M here) and task 8 (step 9: the final M after shrinking)
// Parameter: ScaleFolder (Text), for example C:\Users\<you>\pbi-data\salesboard-scale
// Files: ScaleFolder & "\fact_sales" holds part-000.parquet, part-001.parquet ... (2 or 10 parts), all with the same 18 columns.
// After the source step, keep your own P4 steps, but none that removes a column (task 7).
// Task 7: amount stays Decimal number. Task 8: round amount to 2 decimals before any change to Fixed decimal number.
// Copy the whole M from Advanced Editor over the TODO lines when it works.

// TODO(task 7): the source: the .parquet files of the fact_sales folder, each read with Parquet.Document, combined into one table.
// TODO(task 7): your later P4 steps, with amount as Decimal number.
// TODO(task 8): the shrink steps, one per row of size-log.md ## Changes.
