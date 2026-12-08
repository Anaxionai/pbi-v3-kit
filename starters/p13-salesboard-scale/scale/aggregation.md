# SalesBoard at scale: the aggregation table

<!-- P13 task 12. `Sales Agg`: a hidden calculated table at day and cancellation grain, related to `Date`,
     read by the measure `Revenue Fast` when nothing below the day is filtered. -->

<!-- TODO(task 12): the grain of Sales Agg, COUNTROWS('Sales Agg') and its size from View Metrics. -->

Grain:
Rows:
Size (MB):

## Hits

<!-- TODO(task 12): the three queries of tests/aggregation.dax, run in DAX Studio with Server Timings and Clear on Run.
     A storage engine query on 'Sales Agg' is a hit; on 'Sales' it is a miss. -->

| Query | Hit or miss | Table scanned | Total (ms) |
|---|---|---|---|
| By year | | | |
| By year and month | | | |
| By product category | | | |

## Why not Manage aggregations

<!-- TODO(task 12): two sentences on why Power BI's built-in feature needs a DirectQuery detail table. -->

## Security

<!-- TODO(task 12): what a P11 role on Country would see in Revenue Fast, and why. -->
