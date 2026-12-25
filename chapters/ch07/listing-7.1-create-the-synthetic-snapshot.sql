-- Listing 7.1 — Create the synthetic snapshot
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 7, Section 7.4 Lab Create a Small Claims Snapshot

CREATE TABLE book_agent_dev.claims_lab.reasoning_snapshot (
  claim_id STRING,
  snapshot_date DATE,
  region STRING,
  workflow_status STRING,
  review_due_date DATE,
  currency STRING,
  estimated_loss_amount DECIMAL(12, 2)
) USING DELTA;

INSERT INTO book_agent_dev.claims_lab.reasoning_snapshot VALUES
  ('C1', '2026-10-30', 'WEST', 'NEEDS_INFORMATION',
   '2026-10-28', 'INR', 18000.00),
  ('C2', '2026-10-30', 'WEST', 'READY_FOR_REVIEW',
   '2026-11-02', 'INR', 24000.00),
  ('C3', '2026-10-30', 'WEST', 'CLOSED',
   '2026-10-20', 'INR', 9000.00),
  ('C4', '2026-10-30', 'EAST', 'NEEDS_INFORMATION',
   '2026-10-29', 'INR', NULL),
  ('C5', '2026-10-30', 'EAST', 'READY_FOR_REVIEW',
   '2026-10-30', 'USD', 300.00),
  ('C6', '2026-10-30', 'WEST', 'READY_FOR_REVIEW',
   NULL, 'INR', 0.00);
