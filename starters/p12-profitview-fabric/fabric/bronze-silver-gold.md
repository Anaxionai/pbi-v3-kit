# ProfitView on Fabric: bronze, silver and gold

<!-- P12 tasks 7, 8, 9 and 11. One section per layer, then the pipeline that runs them.
     Desktop-only route: describe your folders under ~/pbi-data/profitview/lake/ and local-lake/build_layers.py instead. -->

```mermaid
flowchart LR
    bronze[Bronze: lakehouse Files]
    silver[Silver: tables]
    gold[Gold: tables]
    model[ProfitView DL]
    %% TODO(task 11): label each arrow with the item that does the work, and add the pipeline.
    bronze --> silver --> gold --> model
```

## Bronze

<!-- TODO(task 7): each folder (ledger, budget, reference), what it holds, its grain
     (one row per ledger line, split by the month the line was keyed in), and why bronze files are never edited. -->

## Silver

<!-- TODO(task 8): each silver table, its column types, what the dataflow changed, and why the update method is Replace, not Append. -->

| Table | Read from | Rows | What changed |
|---|---|---|---|
| silver_ledger | | | |
| silver_budget | | | |
| silver_accounts | | | |
| silver_cost_centres | | | |

## Gold

<!-- TODO(task 9): each gold table, its grain, and why the level columns and the date table are built here, not in the model. -->

| Table | Grain | Rows | Built from |
|---|---|---|---|
| gold_ledger | | | |
| gold_budget | | | |
| gold_account | | | |
| gold_cost_centre | | | |
| gold_date | | | |

## Pipeline

<!-- TODO(task 11): pl_month_end's activities and the on-success link, the schedule, the failure alert,
     and what Direct Lake's automatic updates do after the notebook writes gold. -->
