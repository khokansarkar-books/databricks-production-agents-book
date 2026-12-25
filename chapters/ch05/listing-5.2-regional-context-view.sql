-- Listing 5.2 — Regional context view
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 5, Section 5.6 Lab Create Fictional Claims and a Curated View

CREATE VIEW book_agent_dev.claims_lab.claims_context AS
SELECT
  claim_id,
  region,
  status AS workflow_status,
  currency,
  estimated_loss_amount,
  CASE
    WHEN is_account_group_member('book_claims_contact')
      THEN claimant_email
    ELSE '[REDACTED]'
  END AS claimant_email,
  source_updated_at
FROM book_agent_dev.claims_lab.claims_raw
WHERE
  (region = 'WEST'
   AND is_account_group_member('book_claims_west'))
  OR
  (region = 'EAST'
   AND is_account_group_member('book_claims_east'));
