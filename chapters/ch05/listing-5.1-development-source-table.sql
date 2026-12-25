-- Listing 5.1 — Development source table
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 5, Section 5.6 Lab Create Fictional Claims and a Curated View

SET TIME ZONE 'UTC';

CREATE SCHEMA book_agent_dev.claims_lab;

CREATE TABLE book_agent_dev.claims_lab.claims_raw (
  claim_id STRING,
  region STRING,
  status STRING,
  currency STRING,
  estimated_loss_amount DECIMAL(12, 2),
  claimant_email STRING,
  source_updated_at TIMESTAMP
) USING DELTA;

INSERT INTO book_agent_dev.claims_lab.claims_raw VALUES
  ('CLM-1001', 'WEST', 'NEEDS_INFORMATION', 'INR',
   18000.00, 'west@example.invalid',
   TIMESTAMP '2026-10-29 09:00:00'),
  ('CLM-1002', 'EAST', 'READY_FOR_REVIEW', 'INR',
   24000.00, 'east@example.invalid',
   TIMESTAMP '2026-10-29 09:05:00');
