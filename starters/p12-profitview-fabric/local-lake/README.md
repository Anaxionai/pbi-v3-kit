# ProfitView's local lake: the Desktop-only route of P12

Students without a Fabric trial build the same three layers on their laptop. `build_layers.py` does the work of the lakehouse, the dataflow and the notebook:

| Fabric item | On your laptop |
|---|---|
| Lakehouse `Files/ledger`, `Files/budget`, `Files/reference` (bronze) | `~/pbi-data/profitview/lake/bronze/ledger`, `budget`, `reference`: the CSV files, unchanged |
| Dataflow Gen2 `df_ledger_silver` (silver tables) | `silver()`: `lake/silver/silver_ledger.parquet` and three more |
| Notebook `nb_gold` (gold tables) | `gold()`: `lake/gold/gold_ledger.parquet` and four more |
| SQL analytics endpoint (`checks.sql`) | DuckDB with `read_parquet` over `lake/silver/` and `lake/gold/` |
| Direct Lake model `ProfitView DL` | Your P9 Import model `ProfitView.pbip`, pointed at `lake/gold/*.parquet` through `DataFolder` (task 10) |
| Pipeline `pl_month_end` | Running `build_layers.py` again, then Refresh in Desktop (task 11) |

Run it from your task folder:

```bash
uv run profitview/local-lake/build_layers.py
```

It reads your `--monthly` files from `~/pbi-data/profitview/` and never writes into your repository. The lake folder is data: it stays out of Git like everything in `~/pbi-data/`.

Each function says in its docstring what it must read and write. Write them in task order: `land()` in task 7, `silver()` in task 8, `gold()` in task 9. Until then the script stops at the first function you have not written yet, with a `TODO(task NN)` message.
