-- What: does an SCD type 2 load survive a customer who moves twice in one batch? Everything is rolled back at the end.
-- Task: P3 task 11 (the AI move)
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/tests/moves_twice.sql
-- Run it once with the chat AI's load, then again with your own statements from 09_scd2_customer.sql in its place.

BEGIN TRANSACTION;

-- TODO(task 11): pick one current customer who is not in the batch, and add two batch rows for them to
--   stage.customer_changes: Spain on 2011-05-02 and Italy on 2011-08-01.

-- paste the AI's SQL here (the load under test)

-- TODO(task 11): show that customer's rows in dw.dim_customer, and any customer_id with more than one current row.

ROLLBACK TRANSACTION;

-- TODO(task 11): the row count of stage.customer_changes after the rollback (the batch is unchanged).
