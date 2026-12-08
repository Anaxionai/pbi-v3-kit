-- What: apply the customer change batch as SCD type 2: close a moved customer's current row and add the new version.
-- Task: P3 task 11
-- Run in shopquery/:  sqlcmd -S localhost\\SQLEXPRESS -E -d shopquery -W -s "|" -i warehouse/09_scd2_customer.sql
-- A second run must change nothing. A customer who moves twice in one batch must end with one current row.

-- TODO(task 11): the view stage.latest_changes: each customer's newest batch row only. Then GO.

-- TODO(task 11): in one transaction: close each current row whose country differs from the view
--   (valid_to = changed_on, is_current = 0), then add a current row for each customer who now has none
--   (from changed_on to 9999-12-31, with the region of the new country).

-- TODO(task 11): end with the number of customer rows and of current rows.
