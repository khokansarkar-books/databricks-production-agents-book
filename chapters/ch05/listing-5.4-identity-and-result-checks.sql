-- Listing 5.4 — Identity and result checks
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 5, Section 5.7 Grant and Verify Restricted Access

SELECT
  current_user() AS caller,
  is_account_group_member('book_claims_west') AS west_access,
  is_account_group_member('book_claims_east') AS east_access,
  is_account_group_member('book_claims_contact') AS contact_access;

SELECT
  claim_id, region, workflow_status, currency,
  estimated_loss_amount, claimant_email, source_updated_at
FROM book_agent_dev.claims_lab.claims_context
ORDER BY claim_id;
