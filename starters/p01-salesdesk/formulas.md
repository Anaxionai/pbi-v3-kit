# SalesDesk formulas

Every formula you write in `salesdesk.xlsx`, as text: the column or cell, its first cell with the sheet (such as `Raw!J2`), the formula exactly as you typed it, and one line on what it does.

## Counting problems

<!-- TODO(task 9): each formula that counts a problem in the Raw table (COUNTIF with * and ? wildcards
     counts text patterns), with the cell it sits in. -->

| Column or cell | First cell | Formula | What it does |
|---|---|---|---|

## Cleaning

<!-- TODO(task 10): the seven new columns of Raw: DescClean, CountryClean, QtyNum, PriceNum,
     DateLayout, SaleDate, Revenue. SaleDate must work for all three date layouts, chosen by the
     layout, not for one layout only. Then the check cells: ROWS against COUNT of QtyNum, PriceNum
     and SaleDate, and the earliest and latest SaleDate. -->

| Column or cell | First cell | Formula | What it does |
|---|---|---|---|

## Lookups

<!-- TODO(task 11): Category, CountryName and Region, each on a trimmed key with the not-found value
     "Not in list", and the SUMIF of Not in list revenue. Say which references are fixed and why. -->

| Column or cell | First cell | Formula | What it does |
|---|---|---|---|

## Flags

<!-- TODO(task 12): IsCancelled, IsAdjustment, NoCustomer and IsSale. Every row must be exactly one of
     sale, cancellation or adjustment; a customer cell holding only a space counts as empty. -->

| Column or cell | First cell | Formula | What it does |
|---|---|---|---|

## Checks

<!-- TODO(task 13): the Checks sheet: your five numbers in B2:B6, the difference in D and the
     OK or CHECK test in E. The control totals in C are typed, not formulas. -->

| Column or cell | First cell | Formula | What it does |
|---|---|---|---|

## Live lists

<!-- TODO(task 14): Top10 (the product list, the revenue beside it, the check total, the top ten cut by
     the named cell TopN) and Customer (the customer list, the drop-down in D1 named PickCustomer, and
     the four FILTER columns), each with its sheet and cell. Settings!B1 (TopN, 10) is already in the
     starter workbook. -->

| Column or cell | First cell | Formula | What it does |
|---|---|---|---|

## Growth

<!-- TODO(task 24): the share of all April sales beside TopTenApril, and the Growth sheet's Change,
     Growth and Check columns. Check must say "new" before anything divides by March. Give your MinBase
     value (Settings!B2) and why you chose it. -->

| Column or cell | First cell | Formula | What it does |
|---|---|---|---|

## KPIs

<!-- TODO(task 25): the three KPI cells on Dashboard (GETPIVOTDATA or another formula). -->

| Column or cell | First cell | Formula | What it does |
|---|---|---|---|

## Plan

<!-- TODO(task 26): Plan!B1 to B9: LatestMonth, Orders, Sales revenue, Average order, Cancel rate,
     the two growth inputs and Planned revenue. Every input reads the Sales table for LatestMonth;
     no typed numbers except the two growth inputs. -->

| Column or cell | First cell | Formula | What it does |
|---|---|---|---|
