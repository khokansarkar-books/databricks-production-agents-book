-- Listing 7.3 — Aggregate payments before joining claims
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 7, Section 7.5 Calculate the Metric with Reviewed SQL

WITH payment_rows AS (
  SELECT * FROM VALUES
    ('C1', 'INR', 700.00),
    ('C1', 'INR', 300.00),
    ('C2', 'INR', 200.00)
  AS p(claim_id, currency, paid_amount)
), payments AS (
  SELECT claim_id, currency, SUM(paid_amount) AS paid_amount
  FROM payment_rows
  GROUP BY claim_id, currency
)
SELECT
  c.currency,
  COUNT(*) AS open_claim_count,
  SUM(c.estimated_loss_amount) AS estimated_loss,
  SUM(COALESCE(p.paid_amount, 0)) AS paid_amount
FROM book_agent_dev.claims_lab.reasoning_snapshot c
LEFT JOIN payments p
  ON c.claim_id = p.claim_id AND c.currency = p.currency
WHERE c.snapshot_date = :as_of_date AND c.region = 'WEST'
  AND c.workflow_status IN (
    'NEEDS_INFORMATION', 'READY_FOR_REVIEW'
  )
GROUP BY c.currency;
