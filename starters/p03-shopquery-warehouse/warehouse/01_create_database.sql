-- What: create the database shopquery and its three schemas: stage (the loads), dw (the star) and report (the views Power BI reads).
-- Task: P3 task 7
-- Run in shopquery/, without -d (the database does not exist yet):
--   sqlcmd -S localhost\\SQLEXPRESS -E -i warehouse/01_create_database.sql
-- It must run again without an error: create the database and each schema only when it is missing.

-- TODO(task 7): create the database shopquery only if it does not exist yet, then GO, USE shopquery; and GO.

-- TODO(task 7): create the schemas stage, dw and report, each only if it does not exist yet
--   (CREATE SCHEMA must be alone in its batch: the brief shows how to run it inside EXEC).

-- TODO(task 7): end with a query that lists the three schemas, so the output proves they exist.
