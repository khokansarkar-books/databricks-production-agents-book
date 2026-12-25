-- Listing 6.1 — Parse a small development collection
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 6, Section 6.3 Parse Layout Before Interpreting Meaning

CREATE TABLE book_agent_dev.claims_lab.parsed_docs AS
SELECT
  path AS source_uri,
  sha2(content, 256) AS source_sha256,
  ai_parse_document(
    content, map('version', '2.0')
  ) AS parsed
FROM read_files(
  '/Volumes/book_agent_dev/claims_lab/source_docs',
  format => 'binaryFile'
);
