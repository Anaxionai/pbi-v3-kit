# ShopQuery warehouse model

## Normalised model

<!-- TODO(task 8): the orders in third normal form: CUSTOMER, PRODUCT, INVOICE and INVOICE_LINE with PK and FK marks.
     Below the diagram: two columns of stage.orders that repeat a fact, the normal form each breaks, and the table that now holds it. -->

```mermaid
erDiagram
    %% TODO(task 8): one line per relationship, then each entity with its columns and PK / FK marks
```

## Star schema

<!-- TODO(task 8): FACT_SALES with the ten columns of the brief, DIM_DATE twice (sale date, ship date),
     DIM_PRODUCT and DIM_CUSTOMER, each dimension with its surrogate key and its source key. -->

```mermaid
erDiagram
    %% TODO(task 8): one line per relationship, each with its own label, then each table with its columns
```

## Grain

<!-- TODO(task 8): finish "One row of dw.fact_sales is ...". Name the columns that identify a row, and say from your P2 profile
     why invoice and stock_code are not enough. -->

## Measures

<!-- TODO(task 8): each measure, how it is computed from stage.orders, and whether it is additive. -->

| Measure | Computed as | Additive? |
|---|---|---|

## Decisions

<!-- TODO(task 8): a reason for each rule: each line loaded once; cancellations kept and marked; no customer goes to -1;
     the ship rule; one country for a customer with two; one description for a product with many. -->

### Lost country

<!-- TODO(task 8): the lines with no customer but with a country: what sales by country shows for them in this star,
     and one way to keep their country. -->

## Two answers

<!-- TODO(task 12): which reader needs sales by country at the time of sale, which needs sales by country today,
     one example each, and why the differences add up to 0. -->

## For Power BI

<!-- TODO(task 13): the four report views and their grain, the date table's columns, and that ship_date_key joins
     the date table a second time. -->
