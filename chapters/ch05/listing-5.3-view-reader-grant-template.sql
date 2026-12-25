-- Listing 5.3 — View-reader grant template
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 5, Section 5.7 Grant and Verify Restricted Access

GRANT USE CATALOG ON CATALOG book_agent_dev
TO `<reader-group>`;

GRANT USE SCHEMA ON SCHEMA book_agent_dev.claims_lab
TO `<reader-group>`;

GRANT SELECT ON VIEW book_agent_dev.claims_lab.claims_context
TO `<reader-group>`;
