# SalesBoard model

## Settings

<!-- TODO(task 8): the two Current File options you cleared, and the Global option. -->

## Tables

<!-- TODO(task 8): one row per table: the report view it reads, its grain (what one row is) and its row count.
     Later tasks add rows for Targets (task 11 and 23) and Country (task 23). -->

| Table | View or source | Grain | Rows |
|---|---|---|---|

## Date table source

<!-- TODO(task 13): the view Date reads, the holidays file and its address, why England and Wales, and the new column. -->

## Project

<!-- TODO(task 14): from now on you open the .pbip, and every change also goes into a .pq, .dax or model.md file. -->

## Relationships

<!-- TODO(task 20): each dimension to Sales on its key, one to many, single direction, active.
     TODO(task 22): add the ship date relationship as a dashed (inactive) line. -->

```mermaid
erDiagram
    %% TODO(task 20): one line per relationship, from the one side to the many side, labelled with the key
```

## Filter path

<!-- TODO(task 20): why filters flow from a dimension to the fact and not back; the same customer count in every year;
     why no (Blank) country appears; why Single and not Both, one problem Both would cause, and how one measure
     could still count customers per year. -->

## Date table

<!-- TODO(task 21): range, rows, marked on full_date, related on date_key, the fiscal rule and holiday_name. -->

## Two dates

<!-- TODO(task 22): which measure uses which date, and which relationship is active. -->

## Targets

<!-- TODO(task 23): the grain of Targets, its relationships (Country to Customer and Targets, Date[full_date] to
     Targets[month_start]), why Country exists, and what a product slicer does to Target. -->

## Hidden columns

<!-- TODO(task 25): each column you hid, and why the rule exists. Also the sort by column on month_name. -->

## Formats and folders

<!-- TODO(task 25): each measure's format string and display folder, and why. -->

| Measure | Format | Display folder |
|---|---|---|
