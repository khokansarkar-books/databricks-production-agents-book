-- Listing 6.2 — Prepare reviewed parsing output
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 6, Section 6.4 Prepare Retrieval Units That Preserve Context

CREATE TABLE book_agent_dev.claims_lab.prepared_docs AS
SELECT
  source_uri,
  source_sha256,
  ai_prep_search(parsed) AS prepared
FROM book_agent_dev.claims_lab.parsed_docs;
