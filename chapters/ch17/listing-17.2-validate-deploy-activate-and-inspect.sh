# Listing 17.2 — Validate, deploy, activate, and inspect
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 17, Section 17.6 Deploy Then Activate and Verify

databricks bundle validate --target prod
databricks bundle deploy --target prod
databricks bundle run claims_app --target prod
databricks apps get book-claims-prod --output json
