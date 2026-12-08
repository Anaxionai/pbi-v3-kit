-- What: RFM: recency, frequency and monetary per customer, scores 1 to 5 (5 best), and a segment.
-- Task: P2 task 22
-- Run in shopquery/:  duckdb -markdown ~/pbi-data/shopquery/shop.duckdb < sql/rfm/rfm.sql
-- Rules: sales_clean lines with a customer; recency in days to 2011-12-10; frequency = distinct invoices; monetary = revenue.
-- Scores: NTILE(5), customer_id as the second sort column so ties split the same way every run; the most recent customers get recency 5.
-- Segments, in this order: Champions, At risk, Loyal, New, Lost, else Others (the rules are in the brief).

-- TODO(task 22): CREATE OR REPLACE TABLE rfm AS WITH customer_totals AS (...), scores AS (...) SELECT ...
