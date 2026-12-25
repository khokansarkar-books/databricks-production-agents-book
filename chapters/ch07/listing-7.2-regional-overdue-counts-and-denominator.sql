-- Listing 7.2 — Regional overdue counts and denominator
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 7, Section 7.5 Calculate the Metric with Reviewed SQL

WITH open_claims AS (
  SELECT *
  FROM book_agent_dev.claims_lab.reasoning_snapshot
  WHERE snapshot_date = :as_of_date
    AND workflow_status IN (
      'NEEDS_INFORMATION', 'READY_FOR_REVIEW'
    )
), counts AS (
  SELECT
    region,
    COUNT(*) AS open_claim_count,
    COUNT(review_due_date) AS known_due_count,
    SUM(CASE WHEN review_due_date < snapshot_date
             THEN 1 ELSE 0 END) AS overdue_count
  FROM open_claims
  GROUP BY region
)
SELECT
  region, open_claim_count, known_due_count, overdue_count,
  open_claim_count - known_due_count AS missing_due_count,
  100.0 * overdue_count / NULLIF(known_due_count, 0)
    AS overdue_pct_known_due
FROM counts
ORDER BY region;
