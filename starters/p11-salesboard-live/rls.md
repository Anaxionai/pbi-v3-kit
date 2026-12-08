# SalesBoard row-level security

<!-- P11 task 10. Two roles, both on the `Country` table: `Country Manager` (static) and
     `Regional Manager` (dynamic, USERPRINCIPALNAME() against the hidden `Managers` table).
     `…` below means `<directory>.onmicrosoft.com`, your own directory. Fiscal year 2011 throughout. -->

## Desktop tests

<!-- TODO(task 10): Modeling > View as, four tests. Paste each test's table from the `Security test` page
     (`Country[country]`, `Revenue`, `Target`) into the right row, then write what `Signed In As` showed. -->

| Test | Identity | Roles ticked | Countries seen | Revenue | Target | Signed In As |
|---|---|---|---|---|---|---|
| 1 | (your own) | Country Manager | | | | |
| 2 | europe-manager@… (Other user) | Regional Manager | | | | |
| 3 | uk-manager@… (Other user) | Country Manager, Regional Manager | | | | |
| 4 | nobody@… (Other user) | Regional Manager | | | | |

## SQL

<!-- TODO(task 10): the result of `salesboard/sql/check_rls.sql`: fiscal 2011 Revenue of France, Germany,
     EIRE and United Kingdom from the `report` views, pasted as text. -->

## Roles

<!-- TODO(task 10): one row per rule. A role can have a rule on more than one table. -->

| Role | Table | DAX |
|---|---|---|
| | | |

## Match

<!-- TODO(task 10): for each Desktop test, each country's Revenue against `## SQL`: equal, or the difference and its cause. -->

## Service tests

<!-- TODO(task 10): in the service, More options (...) > Security > Test as role, and Now viewing as each manager.
     Paste what each saw, and what `Signed In As` showed. Desktop-only route: write "Desktop-only route" and why. -->

## Two roles

<!-- TODO(task 10): what a person in both roles sees, and why (roles add up). -->

## Who RLS does not limit

<!-- TODO(task 10): which workspace roles see every row whatever the roles say. -->
