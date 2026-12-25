-- Listing 5.5 — Business-definition comments
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 5, Section 5.8 Supply Business Meaning alongside Authorized Data

COMMENT ON COLUMN
  book_agent_dev.claims_lab.claims_context.estimated_loss_amount
IS 'Estimated loss in currency; not an approved payout.';

COMMENT ON COLUMN
  book_agent_dev.claims_lab.claims_context.workflow_status
IS 'Review workflow position; READY_FOR_REVIEW is not approval.';
