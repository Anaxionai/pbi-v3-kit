// What: a Tabular Editor 2 C# script that changes one property on many Sales columns at once
// Task: P13 task 13
// Run: Power BI Desktop > External tools > Tabular Editor > C# Script tab: paste, F5, then Ctrl+S to save to Desktop.
// Keep this file equal to te-change.md ## Script (AxReview reads the Markdown copy).
//
// The shape: loop over the columns of one table, skip the key columns, set one property on the rest.
//   Model.Tables["Sales"].Columns   every column of Sales
//   c.Name                          the column's name; your key columns end in _key (change the text if yours do not)
//
// TODO(task 13): the foreach loop over Sales' columns, the test on the name, and the one property line from the brief.
