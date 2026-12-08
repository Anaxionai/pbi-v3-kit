# SalesBoard at scale: timings

<!-- P13 tasks 10 and 11. Measure before you fix: Performance Analyzer on every page, then DAX Studio with
     Server Timings and Clear on Run (a cold cache), three runs each, the middle value written down. -->

## Performance Analyzer

<!-- TODO(task 10): the five slowest visuals of the whole report, slowest first. Times in ms. -->

| # | Page | Visual | DAX query | Visual display | Other | Query file |
|---|---|---|---|---|---|---|
| 1 | | | | | | slow/visual-1.dax |
| 2 | | | | | | slow/visual-2.dax |
| 3 | | | | | | slow/visual-3.dax |
| 4 | | | | | | slow/visual-4.dax |
| 5 | | | | | | slow/visual-5.dax |

## Server timings

<!-- TODO(task 10): for each of the five queries, three cold-cache runs; write the middle Total, FE, SE and SE Queries (ms). -->

| # | Total | FE | SE | SE Queries | Runs (Total) |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |

## Diagnosis

<!-- TODO(task 10): per visual: mostly formula engine or storage engine, which measure, and one reason
     from the numbers (a CallbackDataID, many SE queries, or time spent in Visual display). -->

## Rewrites

<!-- TODO(task 11): the measures behind your three slowest visuals. Per measure: what changed in the DAX,
     and the cold-cache middle Total, FE and SE before and after; then each affected visual's
     Performance Analyzer time before and after. -->

| Measure | What changed | Total before | Total after | FE before | FE after | SE before | SE after |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

| Visual | Page | Before (ms) | After (ms) |
|---|---|---|---|
| | | | |
